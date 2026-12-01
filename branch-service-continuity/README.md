# Branch-site service continuity exercise

[Back to portfolio](../README.md)

A fictional branch loses its primary WAN path. The service desk collects separate observations for DNS, ERP and staff sign-in. This exercise draws on my experience supporting multi-site connectivity and ERP services in drilling operations.

Run the offline exercise with Python.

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
