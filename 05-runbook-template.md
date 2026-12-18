# Runbook Template: Operational Task

**Task:** | **Frequency:** | **Owner:** | **Estimated duration:**

## Trigger
Schedule, alert ID or request type that starts this runbook.

## Pre checks
- [ ] System and client confirmed, production safeguards understood
- [ ] Change or incident reference recorded
- [ ] Backup or snapshot state verified where relevant

## Steps
| # | Action | Command / transaction / console path | Expected result |
|---|---|---|---|
| 1 | | | |

## Post checks
- [ ] Service health confirmed from user perspective, not only process status
- [ ] Monitoring green, no new critical alerts
- [ ] Ticket updated with evidence and timestamps

## If it fails
First diagnostic, escalation path, rollback reference. Never improvise silently in production: escalate with evidence attached.
