# Alert Rule Set: SAP BTP, Integration Suite and S/4HANA Connectivity

## Design rules

1. One alert, one owner, one runbook, one ITSM priority. If any of the four is missing, the rule does not go live.
2. Alert on symptoms the business feels (failed messages, tunnel down, certificate expiry inside the action window), then attach the technical cause as context.
3. Every threshold has a reason recorded in the rule catalogue. "Default" is not a reason.
4. Suppression is time boxed and approved. Permanent suppression is deletion with extra steps.
5. Maintenance windows suppress notification, never detection. Events are still recorded for trend reporting.

## Severity model

| Severity | Meaning | ITSM priority | Notify | Response target |
|---|---|---|---|---|
| Critical | Business process stopped or data loss risk | P1 | On call phone plus ITSM | Immediate |
| Major | Degraded, workaround exists, SLA at risk | P2 | On call chat plus ITSM | 30 min |
| Minor | Single interface or non prod impact | P3 | ITSM queue | Next business window |
| Warning | Trend toward failure, e.g. cert expiry, queue growth | P4 | Weekly review board | Planned action |

## Routing pattern

```text
Cloud ALM / Focused Run / Integration Suite
        |
        v
Alert Notification Service (condition, severity, resource labels)
        |
        +--> ITSM ticket (priority mapped, CI and interface attached)
        +--> On call channel for Critical and Major only
        +--> Weekly alert quality review (noisy rules tuned or retired)
```

## Alert payload minimum

Every notification must contain: landscape, subaccount, interface or system, first failed timestamp, error category, link to message monitoring, runbook ID, owner group. An alert that forces the engineer to go hunting for context has already added MTTR.

## Alert quality metrics reviewed weekly

- Alerts per interface per week, and percentage that became incidents
- False positive rate by rule, target below 10 percent
- Mean time to acknowledge by severity
- Repeat alerts for the same root cause within 30 days
- Rules with zero firings in 90 days: keep, test or retire decision recorded
