# RCA Runbook Template: P1/P2 Integration and Platform Incidents

## 1. Incident header

| Field | Value |
|---|---|
| Incident ID / priority | |
| Interface / system / subaccount | |
| Detected at (alert timestamp) | |
| Acknowledged at | |
| Service restored at (business validated) | |
| MTTR (restore minus detect) | |
| Business impact in plain language | |
| Incident commander / technical lead | |

## 2. Timeline (facts only, source for each entry)

| Time | Event | Source (alert, log, message ID, person) |
|---|---|---|
| | First failure | |
| | Alert fired | |
| | Ticket created | |
| | Workaround applied | |
| | Root cause confirmed | |
| | Fix applied | |
| | Business validation complete | |

## 3. Diagnosis path

- First check performed and result:
- Hypotheses ruled out and evidence:
- Known error match searched: yes / no, reference:
- Logs and traces attached: Integration Suite message ID, Cloud Connector trace, Cloud ALM event, HANA or application log extract

## 4. Root cause

Use 5 Whys, stop at a cause the team can change.

1. Why did the interface fail?
2. Why was that condition possible?
3. Why was it not detected earlier?
4. Why did recovery take as long as it did?
5. Why does the system allow this class of failure?

**Root cause statement (one sentence):**

**Contributing factors:**

## 5. Corrective and preventive actions

| # | Action | Type (fix / detect / prevent) | Owner | Due | Verification method | Status |
|---|---|---|---|---|---|---|
| 1 | | | | | | |

Rule: at least one action must improve detection or prevention. "Restarted the service" is restoration, not an RCA outcome.

## 6. SLA and MTTR accounting

- SLA clock start, pause conditions applied, breach yes/no:
- Detection delay, triage delay, diagnosis delay, repair delay (minutes each):
- Which delay will the actions above remove next time:

## 7. Communication record

- Stakeholder updates sent at:
- Final summary sent to:
- Knowledge article created or updated:
