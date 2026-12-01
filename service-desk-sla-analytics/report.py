"""Calculate illustrative elapsed-hour service desk KPIs from a CSV."""
import csv
import sys
from collections import Counter
from datetime import datetime

TARGETS = {'P1': (1,4), 'P2':(4,24), 'P3':(8,72), 'P4':(24,168)}
REQUIRED = {'ticket_id','priority','service','opened_at','responded_at','resolved_at'}


def parse_time(value):
    if not value.strip():return None
    try:
        v=datetime.fromisoformat(value.strip().replace('Z','+00:00'))
    except ValueError as e:
        raise ValueError(f'Bad ISO timestamp {value!r}') from e
    if v.tzinfo is None or v.utcoffset() is None:
        raise ValueError('Timestamps must include UTC offset')
    return v


def summarize(rows):
    rows=list(rows)
    if not rows:
        raise ValueError('At least one ticket required')
    seen=set();resp=resolved=resp_pass=resolved_pass=0;resolve_hours=[];pending_response=0;pending_resolution=0
    priorities=Counter();services=Counter()
    for row in rows:
        if not REQUIRED.issubset(row):raise ValueError(f'Missing columns {sorted(REQUIRED-set(row))}')
        tid=row['ticket_id'].strip()
        if not tid or tid in seen:raise ValueError(f'Duplicate or blank ticket id: {tid!r}')
        seen.add(tid)
        priority=row['priority'].strip()
        if priority not in TARGETS:raise ValueError(f'{tid}: invalid priority')
        priorities[priority]+=1;services[row['service'].strip()]+=1
        start=parse_time(row['opened_at']);first=parse_time(row['responded_at']);end=parse_time(row['resolved_at'])
        if not start:raise ValueError(f'{tid}: opened_at required')
        if first and first < start:raise ValueError(f'{tid}: response before open')
        if end and end < start:raise ValueError(f'{tid}: resolution before open')
        if first and end and first > end:raise ValueError(f'{tid}: response after resolution')
        if first:
            resp+=1
            resp_pass+=((first-start).total_seconds()/3600<=TARGETS[priority][0])
        else:pending_response+=1
        if end:
            resolved+=1
            hours=(end-start).total_seconds()/3600
            resolve_hours.append(hours)
            resolved_pass+=(hours<=TARGETS[priority][1])
        else:pending_resolution+=1
    return {'total':len(rows),'priorities':dict(sorted(priorities.items())),'services':dict(sorted(services.items())),
        'response_evaluated':resp,'response_passed':resp_pass,'response_pending':pending_response,
        'resolution_evaluated':resolved,'resolution_passed':resolved_pass,'resolution_pending':pending_resolution,
        'response_compliance_pct':round(100*resp_pass/resp,1) if resp else None,
        'resolution_compliance_pct':round(100*resolved_pass/resolved,1) if resolved else None,
        'mttr_hours':round(sum(resolve_hours)/len(resolve_hours),2) if resolve_hours else None}


def render(summary):
    def v(x):return 'N/A' if x is None else str(x)
    return ('# Fictional Service Desk Performance Summary\n\n'
            f"- Tickets: **{summary['total']}**\n"
            f"- First-response SLA: **{v(summary['response_compliance_pct'])}%** ({summary['response_passed']}/{summary['response_evaluated']} eligible; {summary['response_pending']} without response timestamps)\n"
            f"- Resolution SLA: **{v(summary['resolution_compliance_pct'])}%** ({summary['resolution_passed']}/{summary['resolution_evaluated']} eligible; {summary['resolution_pending']} unresolved)\n"
            f"- Mean time to resolution: **{v(summary['mttr_hours'])} hours** (resolved tickets)\n\n"
            '## Volume by priority\n' + ''.join(f'- {k}: {x}\n' for k,x in summary['priorities'].items())+
            '\n## Volume by service\n'+''.join(f'- {k}: {x}\n' for k,x in summary['services'].items())+
            '\n*Targets are elapsed-hour lab assumptions; synthetic data only.*\n')


def main(argv=None):
    argv=sys.argv[1:] if argv is None else argv
    if len(argv)!=1:
        print('Usage: python report.py TICKETS.csv',file=sys.stderr);return 2
    try:
        with open(argv[0],encoding='utf-8-sig',newline='') as f:
            reader=csv.DictReader(f)
            if not reader.fieldnames or REQUIRED-set(reader.fieldnames):raise ValueError('Missing required columns')
            result=summarize(reader)
    except (ValueError,OSError) as e:
        print(f'Input error: {e}',file=sys.stderr);return 2
    print(render(result));return 0


if __name__=='__main__':raise SystemExit(main())
