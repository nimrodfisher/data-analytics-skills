---
description: Explain why a metric changed, with data checks, mix vs. rate decomposition, and quantified drivers
argument-hint: "[metric and period, e.g. 'conversion dropped last week']"
---
Use the `metric-movement-explainer` skill to answer: **$ARGUMENTS**

1. Pin down the exact metric definition, filters, and comparison period. Ask only if it can't be inferred from DATA_CONTEXT.md or the conversation.
2. Check whether the change is outside normal variance, then rule out data issues (freshness, partial period, tracking or definition changes).
3. Decompose with `scripts/metric_decomposition.py` (rate or total mode) and drill one level into the top contributor.
4. Match the timing to known events and test each hypothesis.
5. Reply with a headline answer first: the driver's share of the change, rejected hypotheses, which data checks passed, confidence, and next step.
