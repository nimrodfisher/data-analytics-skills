---
description: Design an A/B test with metrics, sample size, duration, and pre-registered decision rules
argument-hint: "[what you're testing and the metric it should move]"
---
Use the `experiment-design` skill to plan: **$ARGUMENTS**

1. Write the hypothesis and pick one primary metric plus 2–4 guardrails.
2. Get the baseline and daily traffic (ask if unknown), then run `scripts/sample_size_calculator.py`. With a fixed deadline, use `--days` to show the detectable effect.
3. Give a feasibility verdict: run as designed, redesign, or don't A/B test.
4. Fill `assets/experiment_plan_template.md`, including decision rules and the QA checklist.
