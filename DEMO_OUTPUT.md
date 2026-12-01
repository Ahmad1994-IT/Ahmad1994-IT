# Lab demonstration — expected flagged findings

These are command-line results from deliberately flawed **synthetic datasets**. Risk findings are intentional; do not mistake them for real-world employer security events.

## network-policy-audit

```text
$ python network-policy-audit/audit.py network-policy-audit/demo_insecure_policies.json
Network policy audit: 2 finding(s)
- HIGH: R-099 allows broad source, destination or all services
- HIGH: R-099 exposes privileged zone to guest
```

## identity-security-audit

```text
$ python identity-security-audit/audit.py identity-security-audit/demo_accounts_at_risk.csv
Identity control audit: 4 finding(s)
- HIGH U001: privileged account has no recorded MFA
- HIGH U002: terminated user remains enabled
- MEDIUM U002: no recorded sign-in for 200 days
- MEDIUM U003: no recorded sign-in for 150 days
```

## backup-dr-readiness

```text
$ python backup-dr-readiness/check.py backup-dr-readiness/demo_recovery_risks.json
DR readiness audit: 3 finding(s)
- HIGH Demo ERP: backup age 144.0h exceeds RPO 24h
- HIGH Demo ERP: restore duration 12h exceeds RTO 8h
- MEDIUM Demo File Share: restore test older than 90 days (320d)
```

## Additional certification-related offline labs (2026-11-17)

All data is fictional. These are repeatable demonstrations, **not output from a real Azure subscription, Intune tenant or Cisco device**.

| Lab | Compliant baseline | Deliberately risky example | Command |
|---|---|---|---|
| Azure governance | 4 resources; 0 findings | Public storage, broad RBAC, unprotected admin ingress, backup/monitoring gaps | `python azure-governance-audit/audit.py azure-governance-audit/demo_risky_inventory.json` |
| Endpoint compliance | 2 devices; 0 findings | 3 devices; **7 findings** | `python endpoint-compliance-audit/audit.py endpoint-compliance-audit/demo_at_risk.csv --as-of 2026-11-17T00:00:00Z` |
| Cisco config drift | 0 findings | **5 findings**, including HTTP, VTY, trunk and access port controls | `python cisco-config-drift/scan.py cisco-config-drift/demo_insecure_switch.txt` |
| Power BI model support | Reference calculations generated | Data validation rejects negative values, invalid breach counts and type errors | `python powerbi-it-operations-kpis/kpis.py powerbi-it-operations-kpis/sample_monthly_kpis.csv` |

Power BI synthetic reference results: Core Network SLA compliance **97.25%**, availability **99.946%**, cost variance **-AUD 200**; Identity Services SLA compliance **97.08%**, availability **99.934%**, cost variance **-AUD 50**. For model assumptions, see the lab README.

**Test status:** Original labs 21 passing tests + four added labs 25 passing tests = **46 passing tests locally**. GitHub Actions will run them after the files are published to a repository that permits Actions.
