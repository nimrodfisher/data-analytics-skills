# Metric Decomposition Guide

Decompose before you drill down. Knowing *which component* moved tells you *which dimension* to drill into.

## Contents
1. Pick the decomposition by metric type
2. Mix vs. rate (ratio metrics)
3. Volume vs. value (additive metrics)
4. Reading the output
5. Data-issue checks that come first

---

## 1. Pick the decomposition by metric type

| Metric type | Examples | Decomposition | Script mode |
|---|---|---|---|
| Additive total | revenue, orders, signups | count × value per unit | `--mode total` |
| Ratio / rate | conversion, churn, CTR, AOV | segment weight × segment rate | `--mode rate` |
| Product of rates | revenue = traffic × CVR × AOV | chain: decompose each factor | run per factor |
| Funnel metric | checkout completion | step-by-step rates | use `funnel-analysis` |

Revenue tree (most common):
```
Revenue = Sessions × Conversion rate × Average order value
        = Active customers × Orders per customer × AOV
```
Compute % change of each factor. They multiply, so log changes add up:
`ln(R_b/R_a) = ln(S_b/S_a) + ln(CVR_b/CVR_a) + ln(AOV_b/AOV_a)`

## 2. Mix vs. rate (ratio metrics)

Overall rate = Σ wᵢ · rᵢ, where wᵢ = segment share of the denominator and rᵢ = segment rate.

Midpoint (symmetric) decomposition, which sums exactly to the total change:
- **Rate effect**ᵢ = (rᵢ,b − rᵢ,a) · (wᵢ,a + wᵢ,b)/2: the segment itself got better or worse
- **Mix effect**ᵢ = (wᵢ,b − wᵢ,a) · (r̄ᵢ − R̄): the segment's share changed. Centered on the overall rate R̄, so a growing *below-average* segment pulls the metric down.

**Why it matters:** "Conversion dropped 14%" may be pure mix (more low-intent paid traffic) with every channel's rate flat. The fix is a marketing-mix conversation, not a product bug hunt.

Simpson's paradox is the extreme case: every segment improves while the total gets worse. Always check mix before claiming a rate change.

## 3. Volume vs. value (additive metrics)

Total = Σ nᵢ · vᵢ (count × value per unit).
- **Volume effect**ᵢ = (nᵢ,b − nᵢ,a) · (vᵢ,a + vᵢ,b)/2
- **Value effect**ᵢ = (vᵢ,b − vᵢ,a) · (nᵢ,a + nᵢ,b)/2

Volume-driven drops point to acquisition, traffic, or availability. Value-driven drops point to pricing, discounts, basket size, or currency.

## 4. Reading the output

- Report shares of change, not just absolute effects: "paid_social explains 71% of the drop".
- Shares can exceed 100% when other segments offset. Say so explicitly.
- If no segment explains >30%, the cause is probably systemic (pricing, site-wide release, seasonality, tracking). Stop drilling by dimension and check the event timeline.
- Drill one level at a time. After finding the top segment, decompose *within* it by the next dimension.

## 5. Data-issue checks that come first

Roughly a third of "metric moves" are data or definition changes. Rule these out before any business explanation:

| Check | How |
|---|---|
| Freshness | Is the latest period complete? Partial days/weeks look like drops. |
| Tracking change | Any tag, SDK, or event-schema release near the change date? |
| Definition change | Did the metric's SQL/dbt model change? Check git history. |
| Filter drift | New test/internal accounts, bot traffic, or excluded regions? |
| Late-arriving data | Does the prior period's value change when re-queried? |
| Time zone / calendar | Week boundaries, DST, holidays shifting between years |
