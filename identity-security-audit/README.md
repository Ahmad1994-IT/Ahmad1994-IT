# Identity Security Audit — Synthetic AD / Entra-style Export

When I review an account export, I look first for access that should already have been removed and privileged accounts missing MFA. This demo uses fictional AD and Entra-style data and also checks stale accounts, duplicate IDs and incomplete records.

```bash
python audit.py sample_users.csv
python audit.py demo_accounts_at_risk.csv
python -m unittest discover -s tests -v
```

Exit codes: `0` no findings, `1` findings, `2` malformed source. No network calls, account mutations or identity-provider credentials. The CSV is fabricated and does **not** imply access to an actual AD/Entra tenant.

## Suggested control workflow

1. Obtain a scoped, authorised directory export; agree a retention policy.
2. Reconcile terminated accounts with HR and service owners.
3. Require MFA or a documented exception for privileged users.
4. Review inactive users, break-glass exceptions and service-account ownership.
5. Record approvals, changes and post-change validation in the service desk.

**Limits:** MFA state and last sign-in can vary by provider, licensing, account type and telemetry access. In production, distinguish cloud MFA registration from enforced conditional access and use provider-native APIs with appropriate permissions.

### Windows PowerShell demonstration

`powershell -File .\Audit-IdentityExport.ps1 -Path .\demo_accounts_at_risk.csv`

PowerShell example is intentionally read-only; Python tests are automated. PowerShell execution has not been validated in this build environment.
