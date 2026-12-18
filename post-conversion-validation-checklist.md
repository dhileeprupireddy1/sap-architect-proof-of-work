# Post Conversion Validation Checklist

## Technical validation
- [ ] System starts clean, no critical dumps in ST22, system log reviewed
- [ ] HANA health: memory, CPU, backup scheduled and first backup successful
- [ ] Batch jobs released in sequence, no duplicate execution
- [ ] Interfaces: queues cleared or reconciled, partner profiles and ports checked
- [ ] Fiori launchpad: catalogs, roles, tile targets open without error
- [ ] Printing, spool, archiving and document management paths tested
- [ ] Authorizations: critical roles tested with real user IDs, SoD spot check
- [ ] Performance: top transactions and reports timed against pre conversion baseline

## Business validation (per process area, named validator)
- [ ] Order to cash: order, delivery, billing, accounting document
- [ ] Procure to pay: purchase order, goods receipt, invoice
- [ ] Record to report: posting, period checks, trial balance tie out
- [ ] Plan to produce / warehouse processes where in scope
- [ ] HR/payroll interfaces where in scope

## Evidence rule
Every checked item records validator, timestamp and evidence reference. "Tested OK" with no name and no time is not validation, it is optimism.

## Hypercare exit criteria
- Incident volume back to baseline trend for agreed consecutive days
- No open P1/P2 conversion defects
- Knowledge transfer to operations complete, runbooks updated with conversion learnings
