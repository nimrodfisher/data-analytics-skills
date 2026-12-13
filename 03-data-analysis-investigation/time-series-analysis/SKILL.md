---
name: time-series-analysis
description: Analyze a metric over time for trend, seasonality, anomalies, growth rates, and a simple forecast with uncertainty. Use when asked whether a trend is real or seasonal, for YoY growth adjusted for seasonality, spotting spikes and dips, building a baseline forecast for planning, or a "what would have happened" counterfactual.
---

# Time Series Analysis

Separate trend from seasonality from noise before telling anyone a metric is "growing".

## When to use
- Is the trend real, or just seasonality?
- Detecting anomalies in a metric stream
- A baseline forecast for planning (staffing, inventory, targets)
- A counterfactual baseline to measure an initiative's impact
- Presenting growth that accounts for seasonal patterns

## Process
1. **Inspect the series**: regular intervals (fill gaps explicitly), the right granularity, and no partial last period or obvious data errors.
2. **Trend, growth, anomalies**: `scripts/ts_analyzer.py --csv data.csv --date-col date --metric-col value --freq weekly --window 4` reports period growth, linear trend, rolling average, and z-score anomalies. Investigate the top anomalies against the event log.
3. **Seasonality**: compare same-period values (YoY, same weekday) and decompose into trend, seasonal, and residual (`seasonal_decompose` in statsmodels if available, or rolling means by season). Strong seasonality makes raw period-over-period comparisons misleading. See `references/ts_patterns_guide.md`.
4. **Forecast (if needed)**: start simple. Seasonal naive (same period last year × trend) or moving average. Use exponential smoothing or ARIMA only if you have ≥ 2 full seasonal cycles and they beat the naive baseline. Backtest on a holdout and report MAPE.
5. **Quantify uncertainty**: always show a range (prediction interval or backtest error band), never a single line.
6. **Report**: `assets/ts_report_template.md` with trend, seasonality, anomalies and explanations, forecast with range, and implications.

## Inputs the skill needs
- Required: date column and one numeric metric (≥ 2 seasonal cycles for seasonality or forecasting)
- Required: granularity and, if forecasting, the horizon
- Optional: event log (releases, campaigns, outages, holidays), known drivers

## Output
- Trend and growth summary, anomaly list with likely causes
- Seasonality assessment
- Forecast table with ranges and backtest accuracy (if requested)

## Common traps
- Calling a seasonal upswing "growth"
- Complex models that don't beat seasonal naive
- Single-number forecasts without a range
- Holidays and calendar shifts (Easter, Black Friday, week 53) misread as anomalies
