# 05. SAP Practice and BASIS Factory Model

**CV result supported:** Mentored 500+ SAP professionals across BASIS, BTP, Integration and Cloud, with repeatable delivery processes.

## What is here

- `05-sop-template.md`: standard operating procedure template used for repeatable BASIS work
- `05-runbook-template.md`: operational runbook template with verification and rollback
- `05-weekly-reporting-automation.py`: working Python script that turns an incident export into a stakeholder weekly report
- `05-sample-incidents.csv`: sample data so the script can be run immediately
- `05-mentoring-log-template.csv`: evidence structure for mentoring and training delivery

## Run the reporting automation

```bash
python 05-weekly-reporting-automation.py 05-sample-incidents.csv weekly-report.md
```

Output: incident volume by priority and tower, SLA adherence, MTTR by priority, ageing backlog and top recurring categories. In production the input is the ITSM export; the calculations and report structure stay the same.

## Factory model idea

Repeatable work gets a template, a checklist and a measure. Engineers then spend judgement on exceptions instead of reinventing routine work, and new joiners become productive against a standard instead of shadowing whoever is free.
