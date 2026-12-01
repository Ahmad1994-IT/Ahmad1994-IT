"""Read Cisco-IOS-like example text and flag departures from a teaching baseline.

Simplified offline text parser; not a Cisco configuration validator and never connects to hardware.
"""
import argparse
import json
from pathlib import Path


def assess(text):
    if not isinstance(text, str):
        raise TypeError('configuration must be text')
    raw = [line.rstrip() for line in text.splitlines()]
    global_cmds = []
    blocks = []
    current = None
    for line in raw:
        stripped = line.strip()
        if not stripped or stripped.startswith('!'):
            if current is not None:
                blocks.append(current)
                current = None
            continue
        if line[:1].isspace() and current is not None:
            current['commands'].append(stripped.lower())
        else:
            if current is not None:
                blocks.append(current)
                current = None
            low = stripped.lower()
            if low.startswith('interface ') or low.startswith('line vty '):
                current = {'name': stripped, 'commands': []}
            else:
                global_cmds.append(low)
    if current is not None:
        blocks.append(current)

    findings = []
    def flag(scope, severity, control, detail):
        findings.append({'scope': scope, 'severity': severity, 'control': control, 'detail': detail})

    if 'ip ssh version 2' not in global_cmds:
        flag('global', 'medium', 'ssh-version', 'Explicit SSHv2 setting was not found')
    if 'ip http server' in global_cmds:
        flag('global', 'high', 'plain-http', 'Unencrypted management HTTP is enabled')

    vty = [b for b in blocks if b['name'].lower().startswith('line vty ')]
    if not vty:
        flag('global', 'medium', 'vty-unverified', 'No VTY block provided to verify remote transport')
    for b in vty:
        transports = [c for c in b['commands'] if c.startswith('transport input ')]
        if transports != ['transport input ssh']:
            flag(b['name'], 'high', 'remote-transport', 'VTY input transport is not explicitly SSH only')

    for b in blocks:
        if not b['name'].lower().startswith('interface '):
            continue
        cmds = b['commands']
        if 'switchport mode trunk' in cmds:
            allowed = [c for c in cmds if c.startswith('switchport trunk allowed vlan ')]
            if not allowed or any(c.endswith(' all') for c in allowed):
                flag(b['name'], 'medium', 'open-trunk', 'Trunk has no restricted allowed-VLAN list')
        if 'switchport mode access' in cmds:
            if 'spanning-tree bpduguard enable' not in cmds:
                flag(b['name'], 'medium', 'access-bpduguard', 'Access port is missing explicit BPDU Guard')
    return sorted(findings, key=lambda x:(x['scope'],x['control']))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('config', type=Path)
    args = parser.parse_args()
    findings = assess(args.config.read_text(encoding='utf-8'))
    print(json.dumps({'finding_count':len(findings),'findings':findings},indent=2))


if __name__ == '__main__':
    main()
