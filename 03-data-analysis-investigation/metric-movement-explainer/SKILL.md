---
name: metric-movement-explainer
description: Explain why a metric moved, splitting a change into data issues, mix vs. rate effects, volume vs. value, and segment contributions. Use when someone asks "why did revenue/conversion/churn/signups drop (or spike)?", when a dashboard number looks wrong, for anomaly investigation, root-cause analysis, or a metric post-mortem.
---

# Metric Movement Explainer

The question every analyst gets weekly: *"Why did X change?"* This skill answers it with numbers that add up: "paid social explains 71% of the drop, mostly from mix", not a list of guesses.

## When to use
- A key metric dropped or spiked and someone wants to know why
- Deciding whether a change is real signal or noise
- A dashboard number "looks wrong" and you need to rule out data issues first
- Writing a post-mortem for an incident that hit business metrics
- Explaining a past trend change (weeks or months ago)

## Process
1. **Pin down the metric**: exact definition, filters, grain, and comparison (WoW, MoM, YoY, vs. target). "Revenue fell" is not specific enough to investigate.
2. **Is it real?** Compare the new value to the trailing 4–8 periods (same weekday/season where relevant): z = (value − mean) / std. Within ±1.5σ, report it as normal variation and stop.
3. **Rule out data issues first**: freshness/partial periods, tracking or definition changes, filter drift, late-arriving data, time zones. See section 5 of `references/decomposition_guide.md`. State which checks passed.
4. **Decompose the metric**: pick the tree for the metric type (see `references/decomposition_guide.md`):
   - Ratio metric: `scripts/metric_decomposition.py --mode rate` → mix vs. rate effect per segment
   - Additive metric: `scripts/metric_decomposition.py --mode total` → volume vs. value effect per segment
   - Product (traffic × CVR × AOV): % change of each factor
5. **Drill down one level at a time**: within the top-contributing segment, decompose by the next dimension (`scripts/drilldown_analyzer.py --csv data.csv --metric revenue --dimension region product_line --period-col month --period-a A --period-b B`). If no segment explains >30%, the cause is systemic, so go to the timeline.
6. **Match to events and test hypotheses**: align the change date with releases, campaigns, pricing, outages, and seasonality. Accept or reject each hypothesis with evidence. See `references/hypothesis_testing_guide.md` and `references/rca_framework.md`.
7. **Write the answer**: headline first, with the quantified driver, rejected hypotheses, data checks passed, confidence, and next actions. Use `assets/rca_report_template.md`.

## Inputs the skill needs
- Required: metric definition and values for both periods (≥30 days of history to test variance)
- Required: data broken down by dimensions (channel, region, platform, segment, plan)
- Optional: change/incident log (releases, campaigns, outages), the decision that depends on the answer

## Output
- One-paragraph answer, e.g.: *"Conversion fell 14% (4.1% → 3.5%). 89% is mix: paid-social traffic grew from 20% to 41% of sessions at half the average conversion rate. Channel-level rates were flat. Data freshness and tracking checks passed."*
- Contribution table (CSV via `--save`) with mix/rate or volume/value per segment
- RCA report (`assets/rca_report_template.md`) with evidence, rejected hypotheses, and recommendations

## Common traps
- Drilling into dimensions before decomposing, which ends in 20 charts and no answer
- Calling a mix shift a "conversion problem" (Simpson's paradox)
- Comparing a partial current period to a full prior period
- Reporting the biggest *absolute* segment change instead of its share of the total change
- Stopping at "what" (the segment) without the "why" (the event that moved it)
