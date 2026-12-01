# Network change validation

[Back to portfolio](../README.md)

After a VLAN or Wi-Fi change, getting a DHCP lease is only one check. Staff still need to sign in, students need the learning portal, and administration traffic needs to stay separate. This local Python demo uses recorded results to show when I’d accept, hold or roll back the change.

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
