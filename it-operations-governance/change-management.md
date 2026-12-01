# Production Change Record — Example Template

| Field | Information required |
|---|---|
| Change ID / requestor | Unique change reference and requester |
| Business justification | User impact, risk reduction or technical requirement |
| Service / technical owner | Who owns the change and validates the result |
| Type / risk classification | Standard, normal or emergency; impact and likelihood |
| Scope | Systems, dependency map, affected stakeholders |
| Approval | Named approver; segregation of duties where possible |
| Implementation window | Expected time and communications plan |
| Pre-checks | Backups, configuration snapshot, health baselines |
| Technical steps | Version-controlled, reproducible task list |
| Verification | Reachability, auth, application use, logs and alerts |
| Rollback criteria | Objective trigger; exact rollback steps and owner |
| Closure | Test evidence, actual outcome, follow-up problems |

## Segmentation example (fictional)

**Request:** allow the Staff VLAN to reach HTTPS application endpoints only.  
**Security constraint:** no broad Staff-to-Admin or Guest-to-infrastructure access.  
**Pre-check:** confirm approved source, destinations, service owners and backup of policy configuration.  
**Test:** verify expected HTTPS access and denied cross-zone probes; check relevant logs.  
**Rollback:** disable the newly introduced rule and restore prior policy if acceptance criteria fail.  
**Close:** peer-review the rule order and record evidence and business sign-off.
