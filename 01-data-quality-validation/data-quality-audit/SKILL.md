---
name: data-quality-audit
description: Formal data quality audit and scorecard covering completeness, duplicates, referential integrity, business-rule validity, and freshness, with severity ratings and a shareable report. Use when validating a pipeline load, onboarding a new data source, investigating "wrong totals" or stale data complaints, or producing a data quality scorecard for governance.
---

# Data Quality Audit

Answers "can we trust this data for reporting?" with scored, evidence-backed checks. For a first look at an unfamiliar dataset, start with `programmatic-eda`.

## When to use
- New data was loaded and must be validated before reports consume it
- A stakeholder flagged wrong totals, unexpected nulls, or stale numbers
- Onboarding a new source before building on it
- A governance process needs a formal quality scorecard

## Process
1. **Completeness**: `scripts/null_counter.py` for a per-column null profile against thresholds for the business context.
2. **Duplicates**: `scripts/duplicate_finder.py` for full-row and key-level duplicates. Decide whether they are intentional (versioning, SCD) or errors (pipeline fan-out, retries).
3. **Referential integrity**: `scripts/referential_integrity.py` for the orphan rate per foreign-key relationship. Orphans silently disappear in inner joins.
4. **Validity**: `scripts/value_range_validator.py` against business rules (ranges, allowed values, formats) from `references/business_rule_patterns.md`.
5. **Freshness**: `scripts/freshness_check.py` compares the latest timestamp to the expected lag or SLA. Also check that the latest period is complete.
6. **Score**: map each finding to a dimension in `references/quality_dimensions.md` and rate it CRITICAL / HIGH / MEDIUM / LOW by downstream impact (which reports and decisions break).
7. **Report**: `assets/audit_report_template.html` (shareable) and `assets/quality_rubric.md` (one-page scorecard). Add recurring checks as dbt tests or pipeline assertions.

## Inputs the skill needs
- Required: dataset or table(s)
- Required: keys and relationships (PKs, FKs)
- Required: business rules (valid ranges, value sets, freshness SLA)
- Optional: severity thresholds, pipeline schedule, list of downstream consumers

## Output
- HTML audit report and one-page quality scorecard
- Per-check pass/fail with counts and examples of failing rows
- Recommended fixes and checks to automate

## Common traps
- Reporting null counts without saying which reports they break
- Calling expected duplicates (history tables) errors, or the reverse
- Checking freshness of the max timestamp but not completeness of the latest day
- A one-off audit with no automated test added afterward
