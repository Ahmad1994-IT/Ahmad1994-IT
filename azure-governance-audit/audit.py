"""Validate a synthetic Azure-style resource inventory against a lab baseline.

No Azure SDK, credentials, subscriptions or provider APIs are used.
"""
import argparse
import json
from pathlib import Path

REQUIRED_TAGS = ('owner', 'environment', 'cost_center')


def assess(resources):
    if not isinstance(resources, list):
        raise ValueError('resources must be a list')
    findings = []
    ids = set()

    def flag(resource_id, severity, code, detail):
        findings.append({'resource': resource_id, 'severity': severity,
                         'control': code, 'detail': detail})

    for index, r in enumerate(resources):
        if not isinstance(r, dict) or not isinstance(r.get('id'), str) or not r['id']:
            raise ValueError(f'resource at index {index} must have a nonempty id')
        rid = r['id']
        if rid in ids:
            raise ValueError(f'duplicate resource id: {rid}')
        ids.add(rid)
        kind = r.get('type')
        if not isinstance(kind, str):
            raise ValueError(f'{rid}: type must be a string')
        tags = r.get('tags', {})
        if not isinstance(tags, dict):
            raise ValueError(f'{rid}: tags must be an object')
        for name in REQUIRED_TAGS:
            if not str(tags.get(name, '')).strip():
                flag(rid, 'medium', 'missing-tag', f'Missing required governance tag: {name}')
        if kind == 'storage':
            for key in ('public_access', 'encryption_at_rest'):
                if not isinstance(r.get(key), bool):
                    raise ValueError(f'{rid}: {key} must be boolean')
            if r['public_access']:
                flag(rid, 'high', 'public-storage', 'Storage public access is enabled')
            if not r['encryption_at_rest']:
                flag(rid, 'high', 'unencrypted-storage', 'Encryption at rest is disabled')
            if str(r.get('minimum_tls', '')) not in ('1.2', '1.3'):
                flag(rid, 'medium', 'weak-tls', 'Storage TLS minimum is below the lab baseline')
        elif kind == 'network_security_group':
            rules = r.get('inbound_rules', [])
            if not isinstance(rules, list):
                raise ValueError(f'{rid}: inbound_rules must be a list')
            for rule in rules:
                if not isinstance(rule, dict):
                    raise ValueError(f'{rid}: inbound rule must be an object')
                if (rule.get('access') == 'Allow' and rule.get('source') in ('0.0.0.0/0', '*', 'Internet')
                        and str(rule.get('destination_port')) in ('22', '3389', '*')):
                    flag(rid, 'high', 'public-admin-port',
                         'Unrestricted inbound administrative port or wildcard is allowed')
        elif kind == 'virtual_machine':
            for key in ('backup_enabled', 'monitoring_enabled'):
                if not isinstance(r.get(key), bool):
                    raise ValueError(f'{rid}: {key} must be boolean')
            if not r['backup_enabled']:
                flag(rid, 'high', 'backup-missing', 'VM backup is not enabled')
            if not r['monitoring_enabled']:
                flag(rid, 'medium', 'monitoring-missing', 'VM monitoring is not enabled')
        elif kind == 'role_assignment':
            if r.get('role') in ('Owner', 'User Access Administrator') and r.get('scope') == '/':
                flag(rid, 'high', 'broad-privilege', 'Privileged role is assigned at root scope')
        else:
            raise ValueError(f'{rid}: unsupported resource type {kind}')
    return sorted(findings, key=lambda f: (f['resource'], f['control']))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('inventory', type=Path)
    args = cli.parse_args()
    data = json.loads(args.inventory.read_text(encoding='utf-8'))
    findings = assess(data['resources'])
    print(json.dumps({'resources_scanned': len(data['resources']),
                      'findings': findings, 'finding_count': len(findings)}, indent=2))


if __name__ == '__main__':
    main()
