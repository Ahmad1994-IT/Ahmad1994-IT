# Network change validation

[Back to portfolio](../README.md)

A rehearsal for a staged VLAN and wireless access change. The Python tool compares recorded checks against an approved baseline and reports **ACCEPT**, **HOLD** or **ROLLBACK** for the operator. It processes local JSON and makes no network connections or configuration changes.

```sh
python3 check.py baseline.json observations.json
```

The sample returns **ROLLBACK** because staff RADIUS sign-in failed. It also lists the unverified student portal check. Exit codes are 0 for accept, 1 for rollback, and 2 for hold or invalid inputs.

| Change step | Evidence or action |
| --- | --- |
| Before change | Record working DHCP, DNS, authentication and portal checks. Export the approved firewall, switch and wireless configuration. Agree on a decision owner and a rollback deadline. |
| Pilot | Apply the change to the pilot area during the agreed window. Record a fresh test for each access role, including whether student access to administration remains blocked. |
| Decide | Escalate a mismatch to the change owner. Hold when evidence is incomplete. Accept only after every required check matches the baseline. |
| Recover | Have the authorised operator restore the approved configuration for the changed layer. Repeat the baseline checks and communicate service status. |

The scenario draws on my work with Cisco switching, SonicWall firewalls, Grandstream Wi-Fi and RADIUS-backed access in education.
