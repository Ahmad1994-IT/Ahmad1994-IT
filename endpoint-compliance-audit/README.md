# Endpoint Compliance Audit — Intune-inspired Offline Lab

**Learning links:** Microsoft 365 administration, endpoint/MD-102 learning, Microsoft Entra identity, endpoint security.

## Scenario
An IT operations team must review fleet compliance before closing the monthly service review. This Python utility reads **fictional device exports** and highlights security and life-cycle gaps.

## Checks
- Device managed and compliant flags
- Disk encryption and endpoint protection status
- Device check-in age (configurable, default 14 days)
- A device still assigned to a user marked departed, requiring review

## Run
```bash
python endpoint-compliance-audit/audit.py endpoint-compliance-audit/sample_devices.csv --as-of 2026-11-17T00:00:00Z
python endpoint-compliance-audit/audit.py endpoint-compliance-audit/demo_at_risk.csv --as-of 2026-11-17T00:00:00Z
python -m unittest discover -s endpoint-compliance-audit/tests -v
```

## Boundaries
**No Intune tenant, Graph API, Defender integration, Windows endpoint or real user data are involved.** Export column names are illustrative. Real-world validation should use authorised reporting APIs and organisation-specific compliance policy; a false compliance flag does not alone prove a specific device setting is missing.

## Questions to discuss
How would you coordinate remediation without disrupting users? What is the right escalation path for an out-of-compliance privileged device? How do you handle joiner/mover/leaver access and data-retention requirements?
