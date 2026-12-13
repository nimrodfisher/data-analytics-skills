---
name: business-metrics-calculator
description: Calculate standard business metrics correctly (SaaS MRR/ARR, churn, NRR, LTV, CAC, payback, quick ratio, DAU/MAU, e-commerce GMV, AOV, conversion, ROAS) with explicit definitions and benchmark comparison. Use when preparing board or investor metrics, when teams disagree on how churn or LTV is calculated, or when benchmarking KPIs against industry standards.
---

# Business Metrics Calculator

Standard metrics, standard definitions, with every choice stated. Most metric fights are about undocumented definition choices.

## When to use
- Board, investor, or leadership metrics need to be defined and computed
- The team disagrees on how churn, LTV, or CAC is calculated
- Benchmarking against industry standards
- Setting up a metric set for a new business or product line

## Process
1. **Identify model and period**: SaaS, e-commerce, marketplace, or app. Month, quarter, or TTM. The model determines which metrics apply. See `references/metric_definitions.md`.
2. **Validate the inputs**: expected row counts, complete periods, plausible dates, consistent currency, test accounts excluded.
3. **Compute core metrics**: SaaS: `scripts/saas_metrics.py --mrr 500000 --new-mrr 40000 --expanded-mrr 25000 --churned-mrr 12000` (MRR movements, ARR, NRR, churn). Unit economics: `--ltv`, `--cac`, `--arpu`, `--gross-margin`, `--monthly-churn` (LTV, LTV:CAC, payback). Engagement: `--dau --mau`. Run `--demo` to see all outputs. For e-commerce, compute GMV, AOV, conversion, and ROAS in SQL/pandas using the formulas in the reference.
4. **State definition choices**: logo vs. revenue churn, gross vs. net, LTV method (simple vs. cohort-based) and lifetime cap, CAC scope (paid only vs. fully loaded).
5. **Benchmark**: grade against the thresholds in `references/metric_definitions.md`, adjusted for stage and segment (SMB vs. enterprise).
6. **Report**: `assets/metrics_report_template.md` with trends, benchmarks, 3–5 insights, and a definitions appendix. Codify agreed definitions with `semantic-model-builder`.

## Inputs the skill needs
- Required: subscription or transaction data (customer ID, date, amount, status) or the aggregate inputs
- Optional: marketing spend (for CAC), targets, segmentation (plan, region, cohort), preferred definitions

## Output
- Metric values with stated definitions
- Benchmark grades
- Metrics report with insights and a definitions appendix

## Common traps
- Simple LTV (ARPU / churn) with very low churn, giving absurd lifetimes. Cap it or use cohorts.
- Monthly churn computed on end-of-period customers instead of start-of-period
- CAC excluding sales salaries while comparing to fully loaded benchmarks
- Mixing logo churn and revenue churn in one sentence
