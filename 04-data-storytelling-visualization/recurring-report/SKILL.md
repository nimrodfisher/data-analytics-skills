---
name: recurring-report
description: Build or automate a weekly or monthly KPI report with a period-over-period table (WoW, MoM, YoY, vs. target), anomaly flags, and short "what changed and why" commentary. Use when asked for a weekly update, monthly business review, KPI digest, or status report, when the same data pull is requested repeatedly, or when an existing report has become a data dump nobody reads.
---

# Recurring Report

A report people read answers in 30 seconds: how are we doing, what changed and why, and what to watch. The script builds the numbers. Your job is the *why*.

## When to use
- Setting up a weekly or monthly KPI update for a team or leadership
- The same ad-hoc pull has been requested twice (automate it)
- Writing this period's commentary for an existing report
- An existing report has grown into a data dump and needs restructuring

## Process
1. **Fix the metric list**: 5–8 KPIs with agreed definitions, always in the same order. Link definitions (`semantic-model-builder` / data context) instead of re-deriving them.
2. **Produce daily data**: one query or extract with one row per day per metric. For rates, export numerator and denominator separately.
3. **Build the KPI table**: `scripts/period_comparison.py --input daily.csv --metrics m1 m2 --period week [--targets m1=value]`. Complete periods only, with vs. prior, vs. last year, vs. trailing average, vs. target, and a ⚠️ flag at |z| ≥ 2.
4. **Explain only what's flagged or decision-relevant**: max 3 bullets, each stating change, driver, and quantified share. Get drivers with `metric-movement-explainer`. Say "within normal range" for the rest.
5. **Write the headline last**: one sentence with a number. Lead with bad news if there is any. See commentary rules in `references/recurring_report_guide.md`.
6. **Assemble and ship**: `assets/weekly_report_template.md` (headline, KPIs, what changed, watchlist with owners, appendix with definitions and data freshness). Check it with `analysis-qa` before the first send.
7. **Automate**: schedule the extract and the script, and keep a human review of the commentary (section "Automating it" in the guide).

## Inputs the skill needs
- Required: daily metric values (CSV/Parquet/Excel or a query that produces them)
- Required: audience and cadence (weekly / monthly)
- Optional: targets, prior reports, known events this period (launches, campaigns, outages)

## Output
- KPI table in Markdown with comparisons and anomaly flags
- Report draft: headline, what changed and why, watchlist, appendix
- Automation notes (schedule, owner, review step)

## Common traps
- Narrating the table ("revenue up 2.4%") instead of explaining it
- Comparing an incomplete current week to a full prior week
- Changing definitions or metric order between issues
- Commenting on every metric, which buries the one that matters
- YoY comparisons across shifted holidays without saying so
