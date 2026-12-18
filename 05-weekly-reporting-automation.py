#!/usr/bin/env python3
"""
Weekly SAP operations reporting automation.

Usage:
    python weekly-reporting-automation.py incidents.csv weekly-report.md

Input CSV columns:
    incident_id, priority, tower, category, opened_at, resolved_at,
    sla_met (yes/no), status

Timestamps: YYYY-MM-DD HH:MM. resolved_at may be empty for open incidents.

Output: Markdown stakeholder report with volume, SLA adherence,
MTTR by priority, ageing backlog and recurring categories.
No external dependencies. Sanitized generic version.
"""
import csv
import sys
from collections import Counter, defaultdict
from datetime import datetime

FMT = "%Y-%m-%d %H:%M"

def parse(value):
    value = (value or "").strip()
    return datetime.strptime(value, FMT) if value else None

def main():
    if len(sys.argv) != 3:
        print(__doc__)
        return 1
    source, target = sys.argv[1], sys.argv[2]
    with open(source, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))

    by_priority = Counter(r["priority"] for r in rows)
    by_tower = Counter(r["tower"] for r in rows)
    by_category = Counter(r["category"] for r in rows)
    open_rows = [r for r in rows if r["status"].strip().lower() != "resolved"]
    resolved = [r for r in rows if parse(r.get("resolved_at"))]

    sla_total = [r for r in rows if r.get("sla_met", "").strip().lower() in ("yes", "no")]
    sla_met = [r for r in sla_total if r["sla_met"].strip().lower() == "yes"]
    sla_pct = (100.0 * len(sla_met) / len(sla_total)) if sla_total else 0.0

    mttr = defaultdict(list)
    for r in resolved:
        hours = (parse(r["resolved_at"]) - parse(r["opened_at"])).total_seconds() / 3600
        mttr[r["priority"]].append(hours)

    now = max((parse(r["opened_at"]) for r in rows), default=datetime.now())
    ageing = Counter()
    for r in open_rows:
        days = (now - parse(r["opened_at"])).days
        bucket = "0-2 days" if days <= 2 else "3-7 days" if days <= 7 else "8-30 days" if days <= 30 else "30+ days"
        ageing[bucket] += 1

    lines = []
    lines.append("# Weekly SAP Operations Report")
    lines.append("")
    lines.append(f"Incidents in period: **{len(rows)}** | Resolved: **{len(resolved)}** | Open: **{len(open_rows)}** | SLA adherence: **{sla_pct:.1f}%**")
    lines.append("")
    lines.append("## Volume by priority")
    lines.append("")
    lines.append("| Priority | Count | MTTR hours |")
    lines.append("|---|---:|---:|")
    for priority in sorted(by_priority):
        values = mttr.get(priority, [])
        avg = f"{sum(values)/len(values):.1f}" if values else "n/a"
        lines.append(f"| {priority} | {by_priority[priority]} | {avg} |")
    lines.append("")
    lines.append("## Volume by tower")
    lines.append("")
    for tower, count in by_tower.most_common():
        lines.append(f"- **{tower}**: {count}")
    lines.append("")
    lines.append("## Top recurring categories (problem management candidates)")
    lines.append("")
    for category, count in by_category.most_common(5):
        lines.append(f"- **{category}**: {count}")
    lines.append("")
    lines.append("## Open backlog ageing")
    lines.append("")
    for bucket in ["0-2 days", "3-7 days", "8-30 days", "30+ days"]:
        lines.append(f"- **{bucket}**: {ageing.get(bucket, 0)}")
    lines.append("")
    lines.append("## Actions for next week")
    lines.append("")
    lines.append("- Review top recurring category and confirm problem record owner.")
    lines.append("- Clear or re-plan every item in the 30+ days bucket.")
    lines.append("- Confirm P1/P2 RCA actions due this week.")
    lines.append("")

    with open(target, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    print(f"Wrote {target} from {len(rows)} incidents. SLA {sla_pct:.1f}%.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
