# DR Runbook and Evidence Checklist

Record actual time for every step. Estimates are not evidence.

| # | Step | Planned | Actual start | Actual end | Evidence |
|---|---|---|---|---|---|
| 1 | Declare test incident, start RTO clock | | | | Bridge log |
| 2 | Confirm failure scenario and decision to recover | | | | Decision record, decision maker |
| 3 | Verify secondary HANA state and last replicated point, record RPO | | | | HSR status output |
| 4 | Execute takeover on secondary | | | | Command log |
| 5 | Start database services, confirm consistency checks | | | | HANA log extract |
| 6 | Reconnect application tier, update connection configuration if required | | | | Connectivity test |
| 7 | Technical validation: logon, batch, interfaces, Fiori | | | | Checklist sign off |
| 8 | Business validation scripts | | | | Validator sign off |
| 9 | Declare service restored, stop RTO clock | | | | Communication record |
| 10 | Fallback and re-establish replication | | | | HSR healthy status |
| 11 | Lessons learned and gap actions assigned | | | | Action list |

## Gap log
| Gap found | Impact on RTO/RPO | Fix | Owner | Due | Retest date |
|---|---|---|---|---|---|

Rule: a gap without a retest date stays open on every report until it is closed by evidence.
