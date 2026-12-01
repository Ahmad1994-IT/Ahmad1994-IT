"""Review a synthetic device inventory against a basic endpoint compliance policy.

This program does not connect to Microsoft Intune or Microsoft Graph.
"""
import argparse
import csv
import json
from datetime import datetime, timezone
from pathlib import Path


def boolean(value, field):
    if str(value).strip().lower() not in ('true', 'false'):
        raise ValueError(f'{field} must be true or false')
    return str(value).strip().lower() == 'true'


def assess(rows, as_of=None, stale_after_days=14):
    as_of = as_of or datetime.now(timezone.utc)
    if as_of.tzinfo is None:
        raise ValueError('as_of must be timezone aware')
    if stale_after_days < 0:
        raise ValueError('stale_after_days must be nonnegative')
    findings = []
    seen = set()
    for row in rows:
        device = row.get('device_id', '').strip()
        if not device or device in seen:
            raise ValueError('device_id is missing or duplicated')
        seen.add(device)
        managed = boolean(row.get('managed'), 'managed')
        compliant = boolean(row.get('compliant'), 'compliant')
        encrypted = boolean(row.get('encrypted'), 'encrypted')
        protection = boolean(row.get('protection_enabled'), 'protection_enabled')
        last = datetime.fromisoformat(row.get('last_checkin_utc', '').replace('Z', '+00:00'))
        if last.tzinfo is None:
            raise ValueError('last_checkin_utc must include timezone')
        age = (as_of - last.astimezone(timezone.utc)).total_seconds() / 86400
        if age < 0:
            raise ValueError(f'{device}: last check-in is in the future')

        def flag(severity, control, detail):
            findings.append({'device_id': device, 'severity': severity,
                             'control': control, 'detail': detail})

        if not managed:
            flag('high','unmanaged','Device is not marked as managed')
        if not compliant:
            flag('high','noncompliant','Compliance status is false')
        if not encrypted:
            flag('high','unencrypted','Disk encryption is not enabled')
        if not protection:
            flag('high','protection-disabled','Endpoint protection is disabled')
        if age > stale_after_days:
            flag('medium','stale-checkin',f'Last check-in was {age:.1f} days ago')
        if row.get('owner_status', '').strip().lower() == 'departed' and managed:
            flag('high','leaver-device','Device is still managed after owner departure; review assignment')
    return sorted(findings, key=lambda x: (x['device_id'], x['control']))


def load(path):
    with Path(path).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('inventory')
    p.add_argument('--as-of', default=None, help='ISO UTC timestamp for reproducible demos')
    args = p.parse_args()
    as_of = datetime.fromisoformat(args.as_of.replace('Z','+00:00')) if args.as_of else None
    rows = load(args.inventory)
    findings = assess(rows, as_of=as_of)
    print(json.dumps({'devices_scanned': len(rows), 'finding_count': len(findings), 'findings':findings}, indent=2))


if __name__ == '__main__':
    main()
