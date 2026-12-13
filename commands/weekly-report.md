---
description: Build this period's KPI report with WoW/YoY comparisons, anomaly flags, and "what changed and why"
argument-hint: "[daily metrics file or query, and week|month]"
---
Use the `recurring-report` skill for: **$ARGUMENTS**

1. Run `scripts/period_comparison.py` on the daily data (complete periods only).
2. For each flagged metric, find the driver with `metric-movement-explainer`. Say "within normal range" for the rest.
3. Write the headline last: one sentence with a number, bad news first.
4. Assemble with `assets/weekly_report_template.md`, then offer to automate it.
