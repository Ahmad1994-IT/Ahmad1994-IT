# IT service operations review

[Back to portfolio](../README.md)

A worked management briefing using a fictional month of service data. It shows how I would turn infrastructure incidents, supplier performance and recovery test findings into decisions for a leadership meeting.

| Measure | Evidence | Assessment |
| --- | --- | --- |
| Incidents within SLA | 84 of 100 eligible incidents | 84% against a 90% target |
| Priority incidents within SLA | 4 of 5 eligible priority incidents | 80% against a 100% target |
| Supplier responses within contract target | 6 of 8 eligible escalations | 75% against a 95% target |
| ERP recovery exercise | Service restored in 38 minutes. Recovered data was 25 minutes behind the interruption. | Recovery time passed. Data recovery missed the target by 10 minutes. |

## Decisions requested

| Decision | Owner | Evidence at next review |
| --- | --- | --- |
| Approve a repeat ERP recovery exercise after reviewing backup frequency and transaction-log coverage. | Infrastructure lead | Validated restore with measured data loss of 15 minutes or less |
| Review the two late supplier responses against the contract and confirm the priority escalation path. | Supplier manager | Incident timestamps, supplier response and named escalation contacts |
| Review missed incident targets with the service desk and agree who takes ownership at each escalation point. | Service desk lead | Examples from the late cases, revised handover and the next month's SLA result |

For the first update during a major outage, report affected services, known user impact, who owns the response and when the next update is due. Follow up after restoration with the timeline, evidence and actions.
