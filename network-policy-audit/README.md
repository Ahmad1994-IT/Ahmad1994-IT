# Network Zone Policy Audit — Enterprise Segmentation Reference Lab

Working with staff, student and administration VLANs made me pay attention to what crosses each boundary. This demo reviews a fictional firewall rule set and flags access I’d want to question before a change window.

## Design

```mermaid
flowchart LR
    Guest[Guest VLAN] --> FW[Firewall / Policy Enforcement]
    Student[Student VLAN] --> FW
    Staff[Staff VLAN] --> FW
    Admin[Admin VLAN] --> FW
    FW --> Apps[Application Services]
    FW --> Core[Core Infrastructure]
```

Zones use demonstration-only RFC1918 networks; they are **not** copied from a workplace. A default-deny firewall posture is assumed. The JSON describes explicit exceptions in priority order.

## Usage

```bash
python audit.py sample_policies.json
python audit.py demo_insecure_policies.json  # exits 1 after reporting findings
python -m unittest discover -s tests -v
```

The command exits `0` for no findings and `1` for findings; `2` for malformed input. Rules are inspected for overbroad access, sensitive-zone exposure, missing deny defaults, duplicate rule IDs and invalid ports. The analyzer does **not** simulate all firewall order/shadowing behaviours and cannot replace vendor config validation.

## Operational decision

Changes to segmentation should have documented business justification, an owner, a scheduled window, explicit source/destination/services, user-acceptance tests, logging criteria and a rollback step. See [change-management.md](../it-operations-governance/change-management.md).
