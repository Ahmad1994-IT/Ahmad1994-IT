# Branch-site service continuity exercise

[Back to portfolio](../README.md)

This exercise draws on my experience supporting multi-site connectivity and ERP in drilling operations. In the fictional outage, DNS comes back over the backup link while ERP is still down and staff sign-in still needs a test. Here’s how I’d hand that over.

```sh
python3 review.py observations.csv
```

| Service | Sample result | Operator decision |
| --- | --- | --- |
| DNS | Primary down, backup up | Record DNS reachability on the backup path. |
| ERP | Both paths down | Escalate to the ERP owner. A working backup link alone does not establish that ERP is available. |
| Staff sign-in | Primary down, backup unverified | Test sign-in from the affected branch before claiming restoration. |

## Incident handover

- Ask the branch contact to confirm which workflows are affected and when symptoms began.
- Have the network operator confirm the alternate path. Record observations service by service and give each unresolved item an owner.
- Update site staff with the confirmed impact, available workarounds and time of the next update.
- Close the incident after the branch contact validates the affected workflows and the service desk records the recovery timeline.

The tool reads synthetic CSV observations. It never connects to infrastructure or triggers failover.
