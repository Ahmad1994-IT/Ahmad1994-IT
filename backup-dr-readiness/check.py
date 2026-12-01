"""Assess documented backup evidence from a fake snapshot; no backup API access."""
import json
import sys
from datetime import datetime
from pathlib import Path


def dt(raw, field):
    try: t=datetime.fromisoformat(raw.replace('Z','+00:00'))
    except (ValueError,AttributeError) as exc:raise ValueError(f'Invalid {field}') from exc
    if t.tzinfo is None or t.utcoffset() is None:raise ValueError(f'{field} requires timezone')
    return t


def assess(data):
    now=dt(data['evaluated_at'],'evaluated_at')
    systems=data.get('systems')
    if not isinstance(systems,list) or not systems:raise ValueError('At least one system is required')
    issues=[];names=set()
    for s in systems:
        name=s['name']
        if not name or name in names:raise ValueError(f'Duplicate or blank name: {name!r}')
        names.add(name)
        rpo=float(s['rpo_hours']);rto=float(s['rto_hours'])
        if not (0<rpo<=8760 and 0<rto<=8760):raise ValueError(f'{name}: invalid RPO/RTO')
        last=dt(s['last_backup_at'],name+' last_backup_at') if s.get('last_backup_at') else None
        if last is None:
            issues.append(f'HIGH {name}: no successful backup timestamp')
        else:
            hours=(now-last).total_seconds()/3600
            if hours<0:raise ValueError(f'{name}: backup in future')
            if hours>rpo:issues.append(f'HIGH {name}: backup age {hours:.1f}h exceeds RPO {rpo:g}h')
        test=dt(s['last_restore_test_at'],name+' last_restore_test_at') if s.get('last_restore_test_at') else None
        if test is None:
            issues.append(f'HIGH {name}: no restore test evidence')
        else:
            days=(now-test).total_seconds()/86400
            if days<0:raise ValueError(f'{name}: restore test in future')
            if days>90:issues.append(f'MEDIUM {name}: restore test older than 90 days ({days:.0f}d)')
        if s.get('restore_test_success') is not True:
            issues.append(f'HIGH {name}: last restore test not documented as successful')
        observed=s.get('observed_restore_hours')
        if observed is None:
            issues.append(f'MEDIUM {name}: observed restore time missing')
        else:
            observed=float(observed)
            if observed<0:raise ValueError(f'{name}: negative observed restore time')
            if observed>rto:issues.append(f'HIGH {name}: restore duration {observed:g}h exceeds RTO {rto:g}h')
    return issues


def main(argv=None):
    argv=sys.argv[1:] if argv is None else argv
    if len(argv)!=1:print('Usage: python check.py BACKUPS.json',file=sys.stderr);return 2
    try:issues=assess(json.loads(Path(argv[0]).read_text(encoding='utf-8')))
    except (OSError,ValueError,TypeError,KeyError,json.JSONDecodeError) as exc:
        print(f'Input error: {exc}',file=sys.stderr);return 2
    print(f'DR readiness audit: {len(issues)} finding(s)')
    for f in issues:print('-',f)
    return 1 if issues else 0


if __name__=='__main__':raise SystemExit(main())
