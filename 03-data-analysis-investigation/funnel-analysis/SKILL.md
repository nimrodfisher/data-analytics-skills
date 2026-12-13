---
name: funnel-analysis
description: Conversion funnel analysis covering step-to-step conversion, drop-off, the biggest-leak step, time-to-convert, and segment comparison. Use when asked where users drop off in signup, checkout, onboarding, or activation, why conversion is low, when comparing funnels by channel or device, or when setting a baseline before an A/B test.
---

# Funnel Analysis

Find the step that loses the most value, then explain why.

## When to use
- Conversion is low and you need to know where users drop
- A release may have hurt one specific step
- Comparing funnels by channel, device, plan, or cohort
- Setting a baseline (and MDE) before an experiment
- Building a recurring funnel monitor

## Process
1. **Define steps and window**: the ordered events and the completion window (session, 24h, 7 days). Decide whether steps must happen in order and whether users can skip. Ambiguity here invalidates everything else. See `references/funnel_design_guide.md`.
2. **Build user-level counts**: from the event log (SQL or pandas), count users reaching each step within the window from their step-1 time. Count users, not events.
3. **Conversion and drop-off**: `scripts/funnel_analyzer.py --steps "Visited,Signed Up,Activated,Paid" --counts "10000,3200,1800,720"` (or `--csv` with step and count columns). Gives step and overall conversion, absolute drop-off, and the highest-impact step.
4. **Time to convert**: median, P75, and P95 time between steps from the event log. Long gaps signal friction even when drop-off looks normal.
5. **Segment**: run the funnel per channel, device, plan, or cohort and find where the worst segment diverges from the best. If overall conversion moved, check mix vs. rate with `metric-movement-explainer`.
6. **Prioritize and report**: rank leaks by users lost × value per conversion. Fill `assets/funnel_report_template.md` with recommendations and the next experiment (see `experiment-design`).

## Inputs the skill needs
- Required: event log (`user_id`, `event_name`, `timestamp`) or step counts
- Required: ordered steps and completion window
- Optional: segment columns, value per conversion

## Output
- Funnel table: step, users, step conversion, overall conversion, drop-off
- Biggest leak with estimated value at stake
- Segment comparison, time-to-convert stats, recommendations

## Common traps
- Counting events instead of unique users
- Mixing time windows across segments or periods
- Comparing funnels with different traffic mix and calling it a conversion change
- Optimizing the biggest percentage drop instead of the biggest value lost
