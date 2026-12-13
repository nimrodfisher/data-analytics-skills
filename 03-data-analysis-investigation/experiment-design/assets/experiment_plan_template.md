# Experiment Plan: [REQUIRED: name]

**Owner:** [REQUIRED] · **Analyst:** [REQUIRED] · **Planned launch:** [REQUIRED: date] · **Status:** Draft / Approved / Running / Done

## 1. Hypothesis
Because [REQUIRED: evidence], we believe [REQUIRED: change] for [REQUIRED: population] will [REQUIRED: increase/decrease] [REQUIRED: primary metric] by at least [REQUIRED: MDE].

## 2. Variants
| Arm | Description | Allocation |
|---|---|---|
| Control | [REQUIRED] | [REQUIRED: 50%] |
| Treatment | [REQUIRED] | [REQUIRED: 50%] |

## 3. Metrics
| Role | Metric | Definition (numerator / denominator) | Expected direction |
|---|---|---|---|
| Primary | [REQUIRED] | [REQUIRED] | [REQUIRED] |
| Guardrail | [REQUIRED] | [REQUIRED] | must not drop more than [REQUIRED] |
| Guardrail | [OPTIONAL] | | |
| Diagnostic | [OPTIONAL] | | |

## 4. Design
- **Randomization unit:** [REQUIRED: user / session / account]
- **Trigger / eligible population:** [REQUIRED: who enters the analysis]
- **Exclusions:** [REQUIRED: internal, bots, existing customers?]
- **Concurrent experiments / interactions:** [OPTIONAL]

## 5. Power and duration
- Baseline: [REQUIRED] · MDE: [REQUIRED: relative %] · α: 0.05 · Power: 80%
- Users per variant: [REQUIRED: from sample_size_calculator.py]
- Eligible traffic/day: [REQUIRED] → **Duration: [REQUIRED] days ([REQUIRED] full weeks)**
- Variance reduction: [OPTIONAL: CUPED on pre-period metric]

## 6. Decision rules (pre-registered)
- Ship if: [REQUIRED: primary significantly positive AND no guardrail significantly worse]
- Don't ship if: [REQUIRED]
- Pre-specified segments: [OPTIONAL: max 3]
- Early stopping: [REQUIRED: none / sequential method + boundaries]

## 7. Risks and QA
- [ ] Events fire correctly in both arms (QA'd on [date])
- [ ] SRM monitoring set up
- [ ] Rollback plan: [REQUIRED]
- Known risks: [OPTIONAL: novelty, seasonality, interference]

## 8. Sign-off
| Role | Name | Date |
|---|---|---|
| Product | [REQUIRED] | |
| Analytics | [REQUIRED] | |
