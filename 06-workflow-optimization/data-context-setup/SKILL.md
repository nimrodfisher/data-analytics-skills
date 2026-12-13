---
name: data-context-setup
description: Set up the business context Claude needs to analyze your data correctly by scaffolding a DATA_CONTEXT.md (grain, keys, joins, metric definitions, gotchas, trusted numbers) from data files or a schema export, and wiring it into CLAUDE.md. Use when starting work on a new warehouse, database, or project, when Claude keeps getting tables or metrics wrong, when tired of re-explaining the schema, or when packaging context for a one-off AI analysis session.
---

# Data Context Setup

AI gets numbers wrong mostly because it doesn't know *your* rules: amounts in cents, test accounts in `orders`, revenue by `completed_at` in UTC. Write them down once and Claude reads them every session.

## When to use
- Starting analysis on a new warehouse, database, or dataset
- Claude keeps picking the wrong table, date column, or metric definition
- Onboarding a teammate (human or AI) onto your data
- A number turned out wrong, so capture the lesson as a gotcha
- Packaging context for a single complex AI-assisted session

## Process
1. **Scaffold from the data**: `scripts/context_scaffold.py --files t1.csv t2.parquet --output DATA_CONTEXT.md`, or `--schema-csv` with an `INFORMATION_SCHEMA.COLUMNS` export. It drafts candidate keys, types, null rates, date ranges, value lists, and join paths, with [REQUIRED] placeholders. With a live warehouse connection, run the profiling queries directly and fill the same template (`assets/context_package_template.md` sections apply).
2. **Fill what only humans know**: interview the data owner with the 5 questions in `references/what_to_capture.md`. Prioritize in this order: **gotchas**, then metric definitions, then grain, then joins, then trusted numbers.
3. **Point to existing truth**: if a semantic layer or dbt metrics exist, link them instead of redefining metrics. Use `semantic-model-builder` to create definitions if none exist.
4. **Keep it lean**: under ~300 lines. Move long column dictionaries to linked files. Check size with `scripts/token_counter.py --input DATA_CONTEXT.md`.
5. **Wire it in**: add `See @DATA_CONTEXT.md for data rules` to the project's `CLAUDE.md` (or upload as project knowledge in Claude.ai). For several domains, keep one file each and index them.
6. **Validate**: ask Claude 3 known questions with known answers (use the trusted numbers). Score with `references/context_quality_rubric.md`. Every wrong answer becomes a new gotcha line.
7. **One-off sessions only**: bundle task, schema, and prior findings with `scripts/context_bundler.py` following `references/context_layering_guide.md`, instead of a persistent file.

## Inputs the skill needs
- Required: table samples (CSV/Parquet/Excel) or a schema export, or warehouse access
- Required: a data owner or SME for business rules
- Optional: existing docs, dbt project, semantic layer, published numbers for tie-out

## Output
- `DATA_CONTEXT.md` with business summary, tables (grain, keys, columns), join paths, metric definitions, gotchas, trusted numbers
- `CLAUDE.md` reference line
- Validation results: known-answer questions passed or failed

## Common traps
- Dumping the full schema. Claude can read the schema; what it lacks is the rules.
- Writing definitions that drift from the dbt/semantic layer. Link, don't copy.
- Never updating it. Add a gotcha every time a number is wrong.
- Putting credentials or connection strings in the file
