# Cutover Runbook Template: ECC to S/4HANA Conversion under RISE PCE

## 1. Cutover header

| Field | Value |
|---|---|
| Source / target release | |
| Database size and growth rate | |
| Business downtime target / hard limit | |
| Mock cycles completed and durations | |
| Go/no-go authority (named person) | |
| Rollback decision deadline | |
| Communication bridge and update cadence | |

## 2. Phase plan

### T minus 4 to 2 weeks: readiness
- Readiness Check findings closed or formally accepted with owner
- Custom code remediation complete, ATC checks clean for in scope objects
- Maintenance Planner stack confirmed, target HANA sizing signed off
- Interface inventory frozen, batch job inventory and freeze rules agreed
- Mock conversion timing analysed: top 5 long running phases with optimisation actions

### T minus 1 week: freeze and prepare
- Transport freeze communicated, emergency change path defined
- Backup and restore test evidence current
- Cutover task list walked through with every owner present
- Business validation scripts and validators named per process area
- Rollback criteria and decision deadline signed by business and IT

### Downtime window: execute
| Block | Activity | Owner | Planned duration | Gate |
|---|---|---|---|---|
| 1 | Business close, batch and interface stop, final delta checks | Customer / SI | | Entry gate |
| 2 | System lock, final backup, SUM/DMO start | SAP ECS with SI oversight | | |
| 3 | SUM phases, DMO migration, downtime optimised steps | SAP ECS | | Checkpoint updates hourly |
| 4 | Post processing, custom code and data conversion checks | SI | | |
| 5 | Technical validation: jobs, interfaces, Fiori, printing, authorizations | SI / BASIS | | Technical gate |
| 6 | Business validation per process area | Business validators | | Go/no-go gate |
| 7 | Interface and batch release in agreed sequence | SI / Operations | | |
| 8 | Hypercare entry, monitoring heightened | Operations | | Exit gate |

### Go/no-go criteria (all must be true)
- Critical business validation scripts passed or defects accepted in writing by process owner
- No open P1 defect, P2 defects have workaround and owner
- Interfaces reconciled, no unexplained message loss
- Performance smoke test within agreed tolerance
- Rollback still technically possible at decision point, or decision explicitly recorded as point of no return

### Rollback triggers
- SUM phase failure with no fix inside the remaining window
- Data conversion error affecting financial integrity
- Validation failure in a legally required process
- Forecast completion beyond hard downtime limit with no compression option

## 3. Downtime optimisation levers

- DMO with system move or near zero downtime approach evaluated against DB size and change rate, decision recorded with evidence from mock
- Table splitting and parallelisation tuned from mock timings, not defaults
- Archiving and data volume reduction before conversion, largest tables reviewed
- Uptime preparation: everything that can run before downtime, does
- Long running custom reports and batch excluded from the window by design

## 4. Communications

- Hourly status to steering group: phase, elapsed, forecast, risks, decisions needed
- Single source of truth: cutover task list with actual start and finish times
- Business message templates prepared in advance for start, extension risk, go live and rollback
