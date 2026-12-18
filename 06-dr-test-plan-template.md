# DR Test Plan Template: SAP HANA Landscape

## 1. Objectives
- Prove recovery within RTO target of ___ and RPO target of ___
- Validate HSR readiness, backup integrity and infrastructure runbooks
- Exercise decision making and communication, not only technology

## 2. Scope
| System | Role | Replication mode | In scope actions |
|---|---|---|---|
| | Primary | | |
| | Secondary | Sync / async | Takeover test |
| | Application tier | | Reconnect and validation |

Out of scope, explicitly:

## 3. Roles
| Role | Name | Responsibility |
|---|---|---|
| DR test lead | | Timeline, go/no-go, evidence |
| HANA/BASIS lead | | Replication checks, takeover, fallback |
| Infrastructure lead | | Network, storage, compute, DNS |
| Business validator | | Service validation scripts |
| Communications | | Stakeholder updates |

## 4. Preconditions
- [ ] Backups current and restore tested separately from replication
- [ ] HSR status healthy, replication lag recorded before test
- [ ] Fallback plan documented, including re-establishing replication after test
- [ ] Change freeze and stakeholder notification complete
- [ ] Evidence folder and timestamp source agreed, single clock for all timings

## 5. Success criteria
- RTO and RPO measured and within target, or gap recorded with owner and fix date
- Business validation scripts passed on recovered system
- No data inconsistency found in reconciliation checks
- Fallback completed and replication healthy at test close

## 6. Risks of the test itself
Test induced outage, replication re-sync load, application reconnect storms. Each with mitigation and abort trigger.
