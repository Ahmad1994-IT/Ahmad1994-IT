"""Validate and aggregate a synthetic IT service KPI dataset for a Power BI lab.

This calculates reference numbers for a report; it does not create a .pbix file.
"""
import argparse
import csv
import json
from pathlib import Path

NUMBERS = ('tickets','sla_breaches','scheduled_minutes','downtime_minutes','actual_cost_aud','budget_cost_aud')

def calculate(rows):
    sums = {}
    for r in rows:
        service = r.get('service', '').strip()
        month = r.get('month', '').strip()
        if not service or not month:
            raise ValueError('service and month are required')
        n = {}
        for key in NUMBERS:
            raw = r.get(key, '')
            try:
                val = int(raw)
            except (ValueError, TypeError):
                raise ValueError(f'{key} must be an integer') from None
            if val < 0:
                raise ValueError(f'{key} must be nonnegative')
            n[key] = val
        if n['sla_breaches'] > n['tickets'] or n['downtime_minutes'] > n['scheduled_minutes']:
            raise ValueError('breaches cannot exceed tickets and downtime cannot exceed scheduled minutes')
        group = sums.setdefault(service, {k:0 for k in NUMBERS})
        for k in NUMBERS:
            group[k] += n[k]

    out=[]
    for service, d in sorted(sums.items()):
        tickets=d['tickets']; sched=d['scheduled_minutes']
        out.append({'service':service,'tickets':tickets,'sla_breaches':d['sla_breaches'],
                    'sla_compliance_pct':round(100*(tickets-d['sla_breaches'])/tickets,2) if tickets else None,
                    'availability_pct':round(100*(sched-d['downtime_minutes'])/sched,3) if sched else None,
                    'actual_cost_aud':d['actual_cost_aud'],
                    'budget_cost_aud':d['budget_cost_aud'],
                    'cost_variance_aud':d['actual_cost_aud']-d['budget_cost_aud']})
    return out


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('csv_path')
    args=p.parse_args()
    with Path(args.csv_path).open(encoding='utf-8-sig',newline='') as f:
        data=list(csv.DictReader(f))
    print(json.dumps(calculate(data),indent=2))

if __name__ == '__main__':
    main()
