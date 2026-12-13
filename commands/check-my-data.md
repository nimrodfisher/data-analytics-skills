---
description: Profile a dataset and audit its quality before analysis (EDA + quality scorecard)
argument-hint: "[file path or table name]"
---
Check whether this data can be trusted: **$ARGUMENTS**

1. Run the `programmatic-eda` skill: overview, grain check, nulls, outliers, distributions.
2. If the data feeds reporting or has keys and relationships, continue with the `data-quality-audit` skill (duplicates, referential integrity, business rules, freshness).
3. Reply with a verdict first (usable / usable with caveats / not usable), then the top issues by severity and the fix for each.
4. If no DATA_CONTEXT.md exists, offer to start one with `data-context-setup` and add any gotchas found.
