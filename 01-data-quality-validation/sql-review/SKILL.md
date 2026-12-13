---
name: sql-review
description: Review SQL for correctness, catching queries that run but return wrong numbers (join fan-out, wrong grain, LEFT JOIN filters, wrong date column, NULL and integer-division traps), plus cost and performance issues. Use before trusting or shipping any query, when AI-generated SQL needs checking, a result looks off, numbers don't match another source, or a query is slow or expensive.
---

# SQL Review

The most dangerous SQL bug doesn't error. It returns a plausible, wrong number. This skill checks **correctness first**, then cost and performance.

## When to use
- Before a query feeds a dashboard, report, or decision
- Reviewing SQL written by an AI assistant or a teammate
- A result "looks off" or doesn't match another source
- A query is slow or expensive on the warehouse
- Porting SQL between engines (Snowflake / BigQuery / Postgres / Redshift / Databricks)

## Process
1. **State intent and grain**: what the query should calculate, and what one output row represents. If you can't state the grain, stop and clarify.
2. **Lint**: `scripts/sql_lint.py --input query.sql --dialect <engine>`. It flags join fan-out, LEFT JOIN filters, NULL comparisons, NOT IN, BETWEEN on dates, average of ratios, integer division, destructive statements, SELECT *, and missing filters. Fix every ERROR. Verify every WARN.
3. **Walk the trap checklist**: `references/ai_sql_traps.md`, covering grain, joins, filters and time, aggregation math, hidden rows. Use `references/sql_anti_patterns.md` for detailed fixes.
4. **Prove the grain**: run the tie-out queries in section 6 of `references/ai_sql_traps.md`: duplicate-key check, COUNT(*) vs COUNT(DISTINCT key) after each join, rows lost by inner joins. For large tables, estimate join blow-up with `scripts/cardinality_estimator.py`.
5. **Tie out one number**: reconcile the headline result against an independent trusted source. Explain any gap above 1–2%. For deeper source conflicts, use `metric-reconciliation`.
6. **Check cost and performance**: parse EXPLAIN or a query profile with `scripts/explain_plan_parser.py`. Check partition pruning, scanned bytes, and engine quirks in `references/engine_specific_guide.md`.
7. **Report**: fill `assets/query_review_template.md` (correctness → performance → style, each with severity and a fix). Add `assets/optimization_recommendations.md` if there are performance issues. Return the corrected query.

## Inputs the skill needs
- Required: the SQL text
- Required: target engine
- Optional: what the query should calculate (business definition), table schemas and row counts, EXPLAIN output, a trusted number to tie out against

## Output
- Findings by severity: correctness issues first, each with the corrected SQL
- Grain and tie-out results (pass/fail with numbers)
- Corrected, commented query (grain stated at the top)
- Performance recommendations, if any

## Common traps
- Approving a query because it runs and the number "looks reasonable"
- `SELECT DISTINCT` added to "fix" duplicates, which hides fan-out instead of fixing the join
- Checking logic but not the metric definition (gross vs. net, which date column, which statuses)
- Reviewing only the final SELECT. Most bugs live in CTEs and joins.
