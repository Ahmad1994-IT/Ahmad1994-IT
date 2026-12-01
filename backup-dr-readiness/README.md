# Backup & Disaster Recovery Readiness Checker

**Goal:** Evaluate a fictional backup catalogue for recovery point and recovery time readiness and overdue restore testing.

```bash
python check.py sample_backups.json
python check.py demo_recovery_risks.json  # exits 1 after reporting findings
python -m unittest discover -s tests -v
```

This lab uses `evaluated_at`, `last_backup_at`, `last_restore_test_at`, `restore_test_success`, `rpo_hours`, `rto_hours` and `observed_restore_hours` to generate actionable control findings.

- **RPO:** Target maximum age of the last successful backup relative to evaluation time.
- **RTO:** Target maximum restoration duration; compared to an observed synthetic drill result.
- **Restore-test freshness:** Warning when no successful test was recorded within **90 days**.
- **Missing evidence:** Treated as a risk to review, never implicitly marked compliant.

Exit codes: `0` no findings, `1` findings, `2` invalid source. This script checks a *catalogue snapshot*, not backup system health in real time.

## Suggested operational controls

A production programme should document service tiers, application dependencies, immutable/offsite copies, backup job alerts, recovery sequencing, recovery ownership, periodic restoration drills, encryption, access separation and evidence retention.
