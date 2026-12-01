# From Learning to Demonstrable Work

This table maps completed programs and areas of professional development to GitHub evidence. The portfolio **does not equate course completion with passing protected vendor/professional certification exams**. Exact credentials can be checked in an independently maintained certificate register when requested.

| Learning program / skill area | Portfolio project(s) | Evidence available today | Stronger optional next step |
|---|---|---|---|
| Microsoft Azure Administrator (AZ-104) learning | [Azure resource governance](azure-governance-audit/) | JSON resource baseline, controls, tests | Build an authorised Azure sandbox with Bicep and Azure Policy |
| Azure architecture (AZ-305) learning | [Azure resource governance](azure-governance-audit/), [DR readiness](backup-dr-readiness/) | Architecture trade-offs, security/availability checks | Architecture decision records; lab landing zone |
| Microsoft 365 administration / Entra | [Identity audit](identity-security-audit/), [endpoint compliance](endpoint-compliance-audit/) | Account and device audit examples | Intune test tenant and Microsoft Graph read-only reporting |
| Endpoint administration (MD-102) learning | [Endpoint compliance](endpoint-compliance-audit/) | Offline device compliance rules, tests | Windows evaluation VM and test device evidence |
| Cisco CCNA / CCNP Enterprise learning | [Network policy](network-policy-audit/), [Cisco drift checker](cisco-config-drift/) | Segmentation checks and config drift | Packet Tracer/CML/EVE-NG lab with configuration evidence |
| Cisco Network Automation learning | [Cisco drift checker](cisco-config-drift/) | Python parser and automated tests | Netmiko/Ansible on an owned simulator, Git-based diffs |
| Google IT Automation with Python | [All Python analyzers](README.md) | Standard-library Python, CSV/JSON parsing and unit tests | Publish code coverage and lint checks |
| Microsoft DevOps Engineering (AZ-400) learning | [GitHub Actions CI](.github/workflows/portfolio-tests.yml) | Declarative automated test workflow | Add policy gates and infrastructure-as-code validation |
| Microsoft Power BI Data Analyst | [IT Operations KPIs](powerbi-it-operations-kpis/) | Synthetic data, DAX measures and Python reference calculations | Create a genuine `.pbix` in Power BI Desktop |
| ITIL 4 learning | [Service desk SLA](service-desk-sla-analytics/), [governance pack](it-operations-governance/) | Incident metrics, change and review templates | Demonstrate recurring incident trend and problem record |
| CISSP / cloud security learning | [Azure audit](azure-governance-audit/), [identity](identity-security-audit/), [network](network-policy-audit/) | Risk identification and control rationales | Add a control-to-risk mapping and audit sign-off workflow |
| PMP / leadership learning | [Governance pack](it-operations-governance/) | 90-day plan, risk register, review framework | Budget model, RAID log, lessons learned and stakeholders |
| AI for Cybersecurity learning | Not yet built | Nothing claimed | Synthetic log-anomaly triage with precision/recall evaluation |
| VMware / Windows Server learning | [Backup readiness](backup-dr-readiness/), [identity](identity-security-audit/) | Generic lab logic only | Authorised Hyper-V/Windows Server evaluation demo |
| Oracle APEX / SQL learning | Not yet built | Nothing claimed | Simple ticket or asset management app with sample database |

## Evidence levels
1. **Runnable offline lab:** executable sample code and tests, no external environment (included now).
2. **Platform lab:** deployed in an authorised test environment with redacted proof (future).
3. **Professional case study:** real scope/role/outcome with employer permission (future).

Do not imply level 2 or 3 based on level 1 artifacts. All sensitive system names, IP addresses, users, keys and business data must remain private.
