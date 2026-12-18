# 06. HANA Disaster Recovery Test Framework

**CV result supported:** Measured RTO and RPO against agreed targets, with gaps found and fixed.

**Stack:** SAP HANA System Replication (HSR), backup and recovery validation, infrastructure coordination across cloud hosted landscapes.

## What is here

- `06-dr-test-plan-template.md`: objectives, scope, roles, success criteria
- `06-dr-runbook-and-evidence-checklist.md`: timed execution steps and evidence capture
- `06-rto-rpo-measurement-sheet.csv`: measurement sheet that separates RTO, RPO and decision time

## Principle

A DR capability that has not been timed is a hope, not a recovery objective. The test measures three clocks separately: time to decide, time to recover the database, and time to validate the business service. Most RTO misses hide in the first and third clocks.
