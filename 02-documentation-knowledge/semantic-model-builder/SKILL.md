---
name: semantic-model-builder
description: Define metrics, dimensions, and entities once as a single source of truth, with YAML following dbt Semantic Layer / MetricFlow conventions plus validation. Use when asked "how is this metric calculated?", when teams report different numbers for the same KPI, when setting up a semantic layer (dbt, Cube, LookML), or when codifying a metric definition so AI and BI tools use it consistently.
---

# Semantic Model Builder

When every analyst (and every AI prompt) re-derives "revenue" from scratch, numbers drift. Define it once, in code.

## When to use
- No canonical definition exists for a metric people argue about
- Multiple teams use different SQL for the same KPI
- Setting up the dbt Semantic Layer / MetricFlow, Cube, or LookML
- Giving AI assistants governed definitions instead of ad-hoc text-to-SQL

## Process
1. **Pick the object type**: metric, dimension, or entity. Use `references/metric_definition_framework.md` for metrics and `references/dimension_hierarchy_patterns.md` for dimensions.
2. **Collect the definition**: formula or SQL, grain, source table, time column and time zone, inclusions and exclusions (test accounts, refunds, statuses), owner, and what a good value looks like. Resolve disagreements with the metric owner now, not in YAML review.
3. **Scaffold**: `scripts/metric_template_generator.py --type metric --name <name>` (also `dimension`, `entity`).
4. **Fill and validate**: `scripts/model_yaml_validator.py --input <file>.yaml` checks required fields, metric types, dimension references, and leftover placeholders.
5. **Align with your tool**: field names and constraints in `references/dbt_semantic_layer_guide.md`. Use `assets/metric_definition.yaml` as the reference shape.
6. **Publish**: save to the project (`assets/metric_definition.yaml`, `dimension_definition.yaml`, `entity_definition.yaml` as templates) and link from `DATA_CONTEXT.md` (see `data-context-setup`) so Claude uses it.

## Inputs the skill needs
- Required: metric or model name and its calculation logic
- Required: business context (who uses it, for what decision)
- Optional: source tables and columns, target framework, existing YAML to validate

## Output
- Validated YAML for metrics, dimensions, and entities
- Validation report
- Plain-language definition for docs and the data context file

## Common traps
- Defining the formula but not the time column or time zone
- Leaving inclusions and exclusions implicit (gross vs. net, test accounts)
- Several "official" definitions with no owner to break ties
- Ratio metrics defined as averages of row-level ratios instead of sum/sum
