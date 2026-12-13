---
name: cohort-analysis
description: Cohort retention analysis, grouping users by signup or first purchase date and tracking how many stay active over time, with retention matrix, heatmap, and curves. Use when asked "are we retaining users better than last quarter?", for N-day/weekly/monthly retention, churn timing, comparing acquisition cohorts by channel or plan, or LTV inputs.
---

# Cohort Analysis

Aggregate retention hides everything. Cohorts show whether newer users behave better or worse, and when they leave.

## When to use
- "Is retention improving?" for a product, feature, or plan
- N-day, weekly, or monthly retention curves
- Comparing cohorts by acquisition channel, plan, geography, or signup period
- Finding the period where users typically churn
- Inputs for LTV or payback calculations

## Process
1. **Define cohort and activity**: cohort grouping (signup month, first purchase week) and what counts as retained (login, purchase, key action). Write both in the report header. "Active" is a decision, not a given.
2. **Get the data**: adapt `scripts/cohort_query.sql` (set `cohort_date` and `activity_date`) to produce `user_id, cohort_date, activity_date`.
3. **Build cohorts**: `scripts/cohort_builder.py --input events.csv --granularity monthly --output cohort_table.csv`.
4. **Retention matrix**: `scripts/retention_matrix.py --input cohort_table.csv --output retention.csv` gives cohort × period retention rates.
5. **Visualize**: `scripts/cohort_visualizer.py --input retention.csv --output heatmap.png` (add `--chart curves` for retention curves). Requires matplotlib and seaborn.
6. **Interpret**: compare curves at the same age (e.g. month-3 retention by cohort), look for where curves flatten (the retained core), and flag cohorts that are too young or too small. See `references/retention_metrics_glossary.md` and `references/cohort_definition_patterns.md`.
7. **Report**: `assets/cohort_report_template.md` and/or `assets/retention_matrix.html` heatmap.

## Inputs the skill needs
- Required: events with `user_id`, cohort date, activity date
- Required: granularity and retention-event definition
- Optional: minimum cohort size (≥ 100 recommended), periods to track, segment attributes

## Output
- Retention matrix CSV, heatmap, and curves
- Report: definitions, key retention numbers, cohort comparison, where users drop, implications

## Common traps
- Comparing recent cohorts with incomplete periods (the right-hand triangle) to mature ones
- Small cohorts producing noisy rates that look like trends
- Mixing "retained in period N" (classic) with "active in N or later" (rolling) definitions
- Calendar-period retention (December cohort) confounded with seasonality
