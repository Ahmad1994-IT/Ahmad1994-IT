# IT Service Desk — SLA Performance Analytics Lab

I’d use this report in a service desk review to answer three questions. Did we respond on time? Did we resolve tickets on time? How long did resolution generally take? Run it against the sample tickets to see the calculations.

```bash
python report.py sample_tickets.csv
python -m unittest discover -s tests -v
```

This is an example of the operational evidence I would bring to an IT Operations Manager, Service Delivery Manager or ITSM review. All ticket names and timestamps are **fictional**.

## SLA assumptions

| Priority | First response target | Resolution target |
|---|---:|---:|
| P1 | 1 elapsed hour | 4 elapsed hours |
| P2 | 4 elapsed hours | 24 elapsed hours |
| P3 | 8 elapsed hours | 72 elapsed hours |
| P4 | 24 elapsed hours | 168 elapsed hours |

- Elapsed clock hours, **not business hours** or pause-adjusted contracts.
- Only tickets with a recorded `responded_at` are evaluated for response SLA.
- Only tickets with a recorded `resolved_at` are evaluated for resolution SLA and MTTR.
- Missing milestones are separately counted as pending, not silently classified compliant.
- Times are ISO 8601 UTC timestamps and must be chronologically valid.

## Management discussion

An executive review would separate P1/P2 incidents, recurrent categories, customer experience, outstanding risks and improvement ownership. Real-world production SLAs also require business calendars, approval of priority definitions, exclusions, pause rules and audit trails.
