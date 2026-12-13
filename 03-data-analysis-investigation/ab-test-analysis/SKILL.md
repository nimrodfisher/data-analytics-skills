---
name: ab-test-analysis
description: Analyze A/B test results with a sample ratio mismatch (SRM) check, conversion rates, lift, confidence intervals, significance, and guardrails, ending in a ship / no-ship / extend recommendation. Use when an experiment has finished, results look promising but uncertain, a test result is disputed, or someone asks "did the variant win?" or "is this significant?"
---

# A/B Test Analysis

Turns experiment data into a defensible decision. To plan a test before launch (sample size, MDE, duration), use `experiment-design`.

## When to use
- An experiment ended and needs a ship / no-ship call
- Results look positive but you're unsure they're significant
- A test is running long without a clear winner
- Results are disputed and need a rigorous, documented analysis

## Process
1. **Confirm the design**: hypothesis, variants, randomization unit, primary metric, guardrails, planned split and duration. Analyze against the pre-registered plan, not what looks good now.
2. **Run the analysis**: `scripts/ab_test_analyzer.py --control-n 5000 --control-conv 480 --treatment-n 5100 --treatment-conv 530 [--split 0.5 --alpha 0.05]` checks **SRM** (chi-square on allocation), per-variant rates, absolute and relative lift, 95% CI, z-test, and p-value for binary metrics. **If SRM fails (p < 0.01), stop**: the assignment is broken and results are invalid. See `references/ab_test_design_guide.md`.
3. **Continuous metrics** (revenue, AOV): use Welch's t-test on per-user values, or bootstrap for skewed data. For ratio metrics where the analysis unit ≠ the randomization unit, use the delta method.
4. **Guardrails**: run the same test per guardrail. A significant degradation blocks shipping, whatever the primary result.
5. **Validity checks**: effect over time (novelty decay?), full weeks covered, no peeking-based stopping, pre-registered segments only (post-hoc segment wins are hypotheses).
6. **Recommend and quantify**: ship / don't ship / extend, with expected annual impact as a range (`impact-quantification`). Fill `assets/ab_test_report_template.md`.

## Inputs the skill needs
- Required: per-variant sample sizes and outcomes (or user-level data)
- Required: the test plan (primary metric, guardrails, planned split)
- Optional: daily data for effect-over-time, value per conversion, business threshold for "worth shipping"

## Output
- SRM result, per-variant metrics, lift with CI, p-value
- Guardrail table
- Decision with rationale and expected impact range
- Experiment report

## Common traps
- Interpreting results despite an SRM failure
- Stopping when p first dips below 0.05 (peeking)
- Declaring a win on a post-hoc segment
- Reporting relative lift without the absolute numbers and CI
- "Not significant" read as "no effect" when the test was underpowered
