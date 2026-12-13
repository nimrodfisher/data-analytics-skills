---
name: experiment-design
description: Design an A/B test before launch, covering hypothesis, primary and guardrail metrics, randomization unit, sample size, minimum detectable effect (MDE), duration, and pre-registered decision rules. Use when planning an experiment, asking "how long should we run this test?", "how many users do we need?", "can we detect a 2% lift?", choosing test metrics, or deciding whether an A/B test is even feasible.
---

# Experiment Design

Most failed experiments were broken before launch. This skill produces a plan that can actually reach a decision. To analyze results after the test, use `ab-test-analysis`.

## When to use
- Planning a new A/B or multivariate test
- "How long do we need to run this?" / "How many users do we need?"
- A fixed timeline: "what's the smallest effect we can detect in 2 weeks?"
- Choosing the primary metric and guardrails
- Deciding whether traffic is too low to A/B test at all

## Process
1. **Write the hypothesis**: Because [evidence], we believe [change] for [population] will move [metric] by ≥ [MDE]. No evidence means deprioritize. See section 1 of `references/experiment_design_guide.md`.
2. **Choose metrics**: exactly one primary metric, 2–4 guardrails (revenue, refunds, latency, unsubscribes), plus diagnostics. Define each as numerator/denominator. Flag ratio metrics where the analysis unit differs from the randomization unit.
3. **Set unit and population**: user, session, or cluster randomization. Trigger only users who can see the change. Define exclusions.
4. **Size it**: `scripts/sample_size_calculator.py --baseline <rate> --mde <relative> --daily-traffic <n>` gives users and days. With a fixed timeline, use `--days N` to get the detectable MDE. Round up to full weeks. Correct for more than 2 arms with `--variants`.
5. **Feasibility check**: if the detectable MDE is larger than any realistic lift, or duration exceeds ~6 weeks, change the design (more sensitive metric, triggering, CUPED, bigger change) or don't A/B test (section 7 of the guide).
6. **Pre-register decision rules**: ship / don't-ship table, early-stopping policy (none, or sequential), and at most 3 pre-specified segments.
7. **Plan QA and write it up**: event QA, SRM monitoring, rollback plan. Fill `assets/experiment_plan_template.md` and get sign-off before launch.

## Inputs the skill needs
- Required: the change being tested and the metric it should move
- Required: baseline value of the primary metric (and std for continuous metrics)
- Required: eligible traffic per day
- Optional: the minimum lift worth shipping, deadline, concurrent tests, guardrail thresholds

## Output
- Experiment plan (`assets/experiment_plan_template.md`): hypothesis, metrics, design, power and duration, decision rules, QA checklist
- Sample size / MDE calculation with the assumptions stated
- Feasibility verdict: run as designed, redesign, or don't test

## Common traps
- Choosing the MDE from what traffic allows instead of what's worth shipping
- Clicks on the new feature as the primary metric (it's a diagnostic)
- Peeking daily and stopping at the first p < 0.05
- Including users who never saw the change, which dilutes the effect
- Running less than a full week
