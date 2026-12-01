# Azure-style Resource Governance Audit — Offline Lab

**Learning links:** Azure administration (AZ-104), Azure architecture (AZ-305), cloud security and risk governance.

## Business problem
A technology manager needs a repeatable way to review whether cloud assets follow a minimum control baseline before a change is approved. This project implements a small **offline inventory assessment**, not a live Azure assessment or an Azure Policy replacement.

## Evidence
- [`audit.py`](audit.py) inspects a **synthetic**, Azure-style JSON inventory.
- [`sample_inventory.json`](sample_inventory.json) represents a compliant lab baseline.
- [`demo_risky_inventory.json`](demo_risky_inventory.json) contains known gaps: publicly accessible storage, weak TLS, unmonitored VM, unrestricted administrative port and privileged role assigned at root scope.
- Unit tests verify expected findings, input validation and duplicate detection.

## Run
```bash
python azure-governance-audit/audit.py azure-governance-audit/sample_inventory.json
python azure-governance-audit/audit.py azure-governance-audit/demo_risky_inventory.json
python -m unittest discover -s azure-governance-audit/tests -v
```

## Design decisions
This is vendor-inspired demonstration logic rather than an Azure SDK client, so it runs without a paid subscription. An enterprise implementation would read ARM/Resource Graph results with delegated least-privilege access and align requirements to an approved policy framework. Root-scope interpretation and tags are **simplifications used only in this lab**. Findings need technical review before changing infrastructure.

## Recruiter discussion
Explain why governance tags support ownership and cost allocation, why unrestricted SSH/RDP ingress is dangerous, what evidence is needed before a production sign-off, and how to operationalise recurring audits.
