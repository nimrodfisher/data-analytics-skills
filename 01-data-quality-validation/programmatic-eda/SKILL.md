---
name: programmatic-eda
description: Systematic exploratory data analysis (EDA) of a new dataset, covering structure, grain, nulls, outliers, distributions, and correlations, with sanity checks before any analysis. Use when receiving a new CSV/Parquet/Excel file or table, when asked "what's in this data?", "profile this dataset", "is this data usable?", or before modeling or statistical tests.
---

# Programmatic EDA

Understand the data before trusting any number from it. Run this first on any new dataset; follow with `data-quality-audit` when the data feeds production reporting.

## When to use
- A new dataset arrives and you need its shape and quality before analysis
- An analysis produced surprising numbers and you want to check the underlying data
- Someone asks "what's in this table?" or "is this data reliable?"
- Before a model or statistical test that assumes clean inputs

## Process
1. **Overview and grain**: `scripts/data_overview.py --input data.csv` for rows, types, memory, and a sample. State the grain (what one row represents) and check that the candidate key is actually unique.
2. **Nulls**: `scripts/null_profiler.py`. Compare against `references/quality_thresholds.md`. Distinguish "missing" from "not applicable".
3. **Outliers**: `scripts/outlier_detector.py` (IQR + z-score). Decide for each: real signal, unit error (cents vs. dollars), test data, or a pipeline bug.
4. **Distributions**: `scripts/distribution_summary.py` for descriptive stats and skew. Look for impossible values (negative ages, future dates) and suspicious spikes (defaults like 0, 1970-01-01, 999).
5. **Relationships**: `scripts/correlation_explorer.py`. Flag |r| > 0.8 as redundancy or leakage.
6. **Checklist sign-off**: `references/eda_checklist.md`. For large files or polars, see `references/pandas_polars_recipes.md`.
7. **Write findings**: full profile in `assets/eda_report_template.md`; top 3–5 issues and next steps in `assets/findings_summary.md`.

## Inputs the skill needs
- Required: dataset path (CSV / Parquet / Excel) or a DataFrame in scope
- Required: what one row should represent (business grain)
- Optional: threshold overrides, columns to skip (PII, blobs, high-cardinality IDs)

## Output
- EDA report with per-column stats (`eda_report_template.md`)
- Findings summary: top issues, severity, recommended fixes (`findings_summary.md`)
- Script console output for interactive inspection

## Common traps
- Skipping the grain check, which leads to wrong denominators and join fan-out later
- Treating default or sentinel values (0, -1, 1900-01-01) as real data
- Dropping outliers without finding out why they exist
- Profiling a sample and reporting it as the full population
