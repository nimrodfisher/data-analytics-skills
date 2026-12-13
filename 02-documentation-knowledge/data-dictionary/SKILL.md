---
name: data-dictionary
description: Document what tables and columns mean, where they come from, and how source fields map to target models. Use when creating a data dictionary or catalog entry, documenting a new table, mapping source-to-target schemas for ETL/dbt, comparing two schemas, or tracing column-level lineage.
---

# Data Dictionary

Two jobs, often done together:
- **Catalog entry**: what one table means (business context, columns, quality, owner, governance).
- **Schema mapping**: how source columns become target columns (transformations, gaps, lineage).

## When to use
- A new table or dataset needs to be discoverable and understood
- Analysts keep asking the same "what does this column mean?" questions
- Integrating a new source or designing an ETL/dbt transformation
- Auditing a migration or tracing where a column came from
- Compliance requires documenting sensitive data (PII, financial)

## Process
1. **Extract technical metadata**: columns, types, keys, row count via `scripts/catalog_extractor.py` (or `INFORMATION_SCHEMA`).
2. **Confirm grain and business purpose**: what one row represents, the owning team, criticality, main use cases. Ask the data owner. Don't guess.
3. **Describe columns**: one plain-language sentence each, example values, business rules (valid values, units, time zone, null meaning). Follow `references/catalog_standards.md`.
4. **Assess quality and lineage**: completeness, freshness, duplicate rate, known issues; upstream sources and downstream consumers.
5. **Map schemas (if integrating)**: run `scripts/schema_compare.py` on source vs. target for name matches and type mismatches. Document each derived mapping as exact SQL (e.g., `amount_cents / 100.0`). Flag unmapped columns on both sides with a decision for each. See `references/schema_mapping_patterns.md`.
6. **Add governance and publish**: access level, sensitivity tags, retention. Fill `assets/catalog_entry_template.md` and/or `assets/schema_mapping_template.md`.

## Inputs the skill needs
- Required: table(s) or schema export
- Required: a data owner or SME to confirm meaning
- Optional: target schema or requirements (for mapping), existing transformation code, governance policies

## Output
- Catalog entry: technical, business, quality, lineage, and governance sections
- Schema mapping: column-by-column rules, gaps, decisions; optionally generated SQL or dbt YAML

## Common traps
- Descriptions that restate the column name ("customer_id: the customer ID")
- Not documenting the grain. That causes most bad joins downstream.
- Silent unit or time-zone assumptions (cents vs. dollars, UTC vs. local)
