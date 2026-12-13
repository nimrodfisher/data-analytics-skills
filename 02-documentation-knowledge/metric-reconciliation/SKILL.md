---
name: metric-reconciliation
description: Find out why two sources disagree on the same metric by computing the gap, tracing both computation paths, locating the divergence point, and documenting the resolution. Use when two dashboards, reports, or teams show different numbers for the same KPI, when finance and product numbers don't match, after a pipeline migration, or when a stakeholder asks "which number is right?"
---

# Metric Reconciliation

"Why does the dashboard say $1.24M and finance says $1.18M?" Almost always the cause is a definition, timing, or join difference, not a mystery. Trace it step by step.

## When to use
- Two dashboards or reports show different values for the same KPI
- Finance vs. product vs. marketing numbers don't match
- Validating a new data model or pipeline against the legacy one
- A metric shifted after a pipeline or schema change
- Deprecating a reporting source and proving the replacement matches

## Process
1. **Pin both definitions**: numerator, denominator, filters, date column, time zone, currency, and refresh time for each source. Definition mismatch is the most common cause.
2. **Pull same-period values**: from each source, with row counts and the query or calculation path.
3. **Compute the gap**: `scripts/reconcile_metrics.py --values A B --metric <name> --tolerance 0.01`, or `--source-a/--source-b` with CSVs. Within the agreed tolerance (see `references/reconciliation_patterns.md`), document it and close.
4. **Bisect the computation path**: compare the two paths stage by stage (raw rows → filters → joins → dedup → aggregation) until the numbers diverge. Usual suspects: join type, filter order, null handling, date truncation and time zone, dedup logic, late-arriving data, FX rates.
5. **Classify the root cause**: definition mismatch, timing/freshness, grain/aggregation, or a bug. Quote the diverging code. Use the patterns in `references/reconciliation_patterns.md`.
6. **Resolve and document**: fix the bug or declare the canonical source and definition, then fill `assets/reconciliation_report_template.md`. Feed the agreed definition into `semantic-model-builder` and add a gotcha to the data context.

## Inputs the skill needs
- Required: metric name and each source's definition or query
- Required: the period showing the discrepancy and both values
- Optional: row-level extracts for line-by-line diff, recent pipeline/schema changes

## Output
- Reconciliation report: source A vs. B, gap, divergence point, root cause, resolution
- Corrected query or pipeline fix (if a bug)
- Agreed tolerance and canonical definition

## Common traps
- Comparing totals refreshed at different times
- Reconciling the aggregate only. Diffing at row level finds the cause faster.
- "Fixing" the gap with a plug instead of finding the divergence
- Declaring a winner without updating the definition everywhere it is used
