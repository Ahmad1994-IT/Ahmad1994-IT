# Endpoint Compliance Audit — Intune-inspired Offline Lab

I built this to practise reviewing an Intune-style device export. It uses fictional records to show which devices I’d look at first and what I’d ask the support team to verify.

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
