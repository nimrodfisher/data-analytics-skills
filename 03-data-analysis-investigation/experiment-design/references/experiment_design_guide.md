# Experiment Design Guide

Most failed A/B tests were broken before launch: underpowered, with the wrong metric, or with no decision rule. Design decisions are cheap before launch and impossible to fix after.

## Contents
1. Hypothesis
2. Metrics: primary, guardrails, diagnostics
3. Randomization unit and population
4. Power, MDE, and duration
5. Decision rules (pre-registered)
6. Threats to validity
7. When NOT to A/B test

---

## 1. Hypothesis
Template: **Because** [evidence], **we believe** [change] **for** [population] **will** [move metric] **by** [≥ MDE], **measured by** [primary metric] **over** [duration].

A hypothesis with no evidence line is a guess. Prioritize a different test.

## 2. Metrics

| Role | Count | Purpose | Example |
|---|---|---|---|
| **Primary (OEC)** | exactly 1 | Decides ship / no-ship | checkout conversion per visitor |
| **Guardrails** | 2–4 | Must not degrade | revenue per visitor, refund rate, latency, unsubscribes |
| **Diagnostics** | any | Explain *why* | step-level funnel rates, clicks on new element |

Good primary metrics are sensitive (move within weeks), attributable (the change can plausibly move them), and aligned with long-term value. Clicks on the new button are a diagnostic, not a primary metric.

**Ratio metrics:** if the randomization unit (user) differs from the analysis unit (session, order), use the delta method or bootstrap. A naive t-test understates variance.

## 3. Randomization unit and population
- **User-level** (default): consistent experience; needs a stable ID.
- **Session or page-level**: more power, but users see both versions. Avoid for anything visible.
- **Cluster-level** (account, region, store): needed when users interact (marketplaces, team products, network effects).
- **Triggering:** include only users who could see the change (e.g. reached checkout). Including everyone dilutes the effect and needs far more traffic.

## 4. Power, MDE, and duration
- **MDE** = the smallest effect worth detecting, a *business* choice: "below +3% it's not worth maintaining."
- Defaults: α = 0.05 two-sided, power = 80%.
- Run `scripts/sample_size_calculator.py`:
  - know your MDE → get users and days
  - fixed timeline → get the MDE you can detect (if it's larger than any realistic lift, don't run it)
- **Run in full weeks** (minimum 1, typically 2–4) to cover weekday/weekend cycles.
- More than 2 arms: correct for multiple comparisons (the calculator applies Bonferroni).
- **Variance reduction (CUPED):** adjusting with the pre-period metric often cuts the required sample by 20–50%.

## 5. Decision rules (write them before launch)

| Primary result | Guardrails | Decision |
|---|---|---|
| Significant positive | All OK | Ship |
| Significant positive | One significantly worse | Discuss trade-off; usually don't ship |
| Not significant | OK | Don't ship for the metric; ship only if there's a strategic reason (state it) |
| Significant negative | — | Don't ship; learn why |

- **No peeking:** decide the duration in advance. If you must monitor early, use sequential testing (e.g. alpha spending) and say so.
- Specify segment analyses in advance. Post-hoc segment wins are hypotheses for the next test.

## 6. Threats to validity
| Threat | Mitigation |
|---|---|
| Sample ratio mismatch | Chi-square check on allocation daily; investigate if p < 0.01 |
| Novelty / primacy effect | Run ≥ 2 weeks; plot the effect over time |
| Interference between arms | Cluster randomization |
| Concurrent tests | Mutually exclusive layers, or check interaction |
| Seasonality / holidays | Avoid launching across major events |
| Instrumentation bugs | A/A test or a pre-launch QA checklist on event logging |
| Bot / internal traffic | Exclude before analysis, identically in both arms |

## 7. When NOT to A/B test
- Traffic too low: the MDE you can detect exceeds any realistic effect. Use before/after with a holdout, or qualitative research.
- The change is legally or ethically required, or reverting it is costly (pricing promises).
- The effect only shows over months (brand, retention). Use a long-term holdout instead.
