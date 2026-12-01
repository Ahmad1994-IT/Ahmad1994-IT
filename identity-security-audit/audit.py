"""Read-only identity hygiene assessment of a synthetic / exported CSV."""
import csv
import sys
from pathlib import Path

REQUIRED = {'user_id','display_name','department','status','enabled','privileged','mfa_enabled','last_signin_days'}


def truth(value, label):
    if value.lower() not in ('true','false'):
        raise ValueError(f'{label} must be true or false')
    return value.lower() == 'true'


def assess(rows):
    findings, ids = [], set()
    for row_num, row in enumerate(rows, 2):
        if not isinstance(row, dict):
            raise ValueError(f'Row {row_num} invalid')
        missing = REQUIRED - row.keys()
        if missing:
            raise ValueError(f'Missing columns: {sorted(missing)}')
        uid = row['user_id'].strip()
        if not uid:
            raise ValueError(f'Row {row_num}: user_id empty')
        if uid in ids:
            findings.append(f'MEDIUM {uid}: duplicate user ID')
        ids.add(uid)
        enabled = truth(row['enabled'].strip(), 'enabled')
        privileged = truth(row['privileged'].strip(), 'privileged')
        mfa = truth(row['mfa_enabled'].strip(), 'mfa_enabled')
        status = row['status'].strip().lower()
        if status not in {'active','terminated','leave'}:
            raise ValueError(f'{uid}: invalid status {status}')
        try:
            inactive = int(row['last_signin_days'])
        except (ValueError, TypeError) as exc:
            raise ValueError(f'{uid}: invalid last_signin_days') from exc
        if inactive < 0: raise ValueError(f'{uid}: days cannot be negative')
        if status == 'terminated' and enabled:
            findings.append(f'HIGH {uid}: terminated user remains enabled')
        if enabled and privileged and not mfa:
            findings.append(f'HIGH {uid}: privileged account has no recorded MFA')
        if enabled and inactive >= 90:
            findings.append(f'MEDIUM {uid}: no recorded sign-in for {inactive} days')
        if status == 'leave' and enabled:
            findings.append(f'REVIEW {uid}: leave status; confirm conditional access policy')
    return findings


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1:
        print('Usage: python audit.py USERS.csv', file=sys.stderr)
        return 2
    try:
        with open(argv[0], newline='', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            if not reader.fieldnames or REQUIRED - set(reader.fieldnames):
                raise ValueError(f'Missing columns: {sorted(REQUIRED-set(reader.fieldnames or []))}')
            issues = assess(reader)
    except (OSError, ValueError) as exc:
        print(f'Input error: {exc}', file=sys.stderr)
        return 2
    print(f'Identity control audit: {len(issues)} finding(s)')
    for issue in issues: print('-', issue)
    return 1 if issues else 0


if __name__ == '__main__': raise SystemExit(main())
