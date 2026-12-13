"""
Period comparison for recurring reports (weekly / monthly KPI updates).

Takes daily metric values and produces, per metric, for the latest COMPLETE
period: value, vs prior period, vs same period last year, vs trailing average,
an anomaly flag (z-score vs trailing periods), and an optional target gap.
Prints a Markdown table ready to paste into a report.

Usage:
    python period_comparison.py                                   # demo
    python period_comparison.py --input daily.csv --date-col date \
        --metrics revenue orders signups --period week
    python period_comparison.py --input daily.csv --date-col date \
        --metrics revenue --period month --agg sum --targets revenue=1200000

Input: one row per day (or per day x segment, summed). Use --agg mean for
rate metrics already computed daily (better: pass numerator and denominator
as separate sum metrics and compute the rate in the report).
"""

import argparse
import sys

import numpy as np
import pandas as pd

FREQ = {"week": "W-SUN", "month": "MS"}


def load(path: str) -> pd.DataFrame:
    if path.endswith(".parquet"):
        return pd.read_parquet(path)
    if path.endswith((".xlsx", ".xls")):
        return pd.read_excel(path)
    return pd.read_csv(path)


def compare(df, date_col, metrics, period="week", agg="sum", trailing=4, targets=None):
    d = df.copy()
    d[date_col] = pd.to_datetime(d[date_col])
    daily = d.groupby(date_col)[metrics].sum() if agg == "sum" else d.groupby(date_col)[metrics].mean()
    last_day = daily.index.max()

    if period == "week":
        g = daily.resample("W-SUN").agg(agg)
        complete = g[g.index <= last_day]               # week labelled by its Sunday
        days_in = daily.resample("W-SUN").size()
        complete = complete[days_in.reindex(complete.index) == 7]
        yoy_lag = 52
        label = lambda ts: f"week ending {ts:%Y-%m-%d}"
    else:
        g = daily.resample("MS").agg(agg)
        month_end = g.index + pd.offsets.MonthEnd(0)
        complete = g[month_end <= last_day]
        yoy_lag = 12
        label = lambda ts: f"{ts:%B %Y}"

    if len(complete) < 2:
        raise ValueError("Need at least two complete periods")
    cur_ts = complete.index[-1]
    rows = []
    for m in metrics:
        s = complete[m]
        cur, prev = s.iloc[-1], s.iloc[-2]
        hist = s.iloc[-1 - trailing:-1]
        avg, std = hist.mean(), hist.std(ddof=1)
        yoy = s.iloc[-1 - yoy_lag] if len(s) > yoy_lag else np.nan
        z = (cur - avg) / std if std and not np.isnan(std) and std > 0 else np.nan
        row = {"metric": m, "value": cur,
               "vs_prior": cur / prev - 1 if prev else np.nan,
               "vs_last_year": cur / yoy - 1 if yoy and not np.isnan(yoy) else np.nan,
               f"vs_{trailing}p_avg": cur / avg - 1 if avg else np.nan,
               "z": z, "flag": "⚠️" if abs(z) >= 2 else ""}
        if targets and m in targets:
            row["vs_target"] = cur / targets[m] - 1
        rows.append(row)
    partial = daily.index.max() > (cur_ts if period == "week" else cur_ts + pd.offsets.MonthEnd(0))
    return pd.DataFrame(rows), label(cur_ts), partial


def to_markdown(t: pd.DataFrame, title: str, partial: bool) -> str:
    def pct(x):
        return "n/a" if pd.isna(x) else f"{x:+.1%}"

    def num(x):
        return f"{x:,.0f}" if abs(x) >= 100 else f"{x:,.3g}"

    cols = [c for c in t.columns if c.startswith("vs_")]
    head = "| Metric | Value | " + " | ".join(c.replace("vs_", "vs ").replace("_", " ") for c in cols) + " | Flag |"
    lines = [f"**{title}**", "", head, "|" + "---|" * (len(cols) + 3)]
    for _, r in t.iterrows():
        lines.append(f"| {r.metric} | {num(r.value)} | " + " | ".join(pct(r[c]) for c in cols) + f" | {r.flag} |")
    lines.append("")
    lines.append("⚠️ = more than 2 standard deviations from the trailing average: explain it in the commentary.")
    if partial:
        lines.append("Note: the current period is incomplete and was excluded.")
    return "\n".join(lines)


def demo():
    rng = np.random.default_rng(7)
    days = pd.date_range("2025-11-01", "2026-12-10", freq="D")
    weekly = 1 + 0.25 * (days.dayofweek < 5)
    trend = np.linspace(1, 1.3, len(days))
    revenue = 40_000 * weekly * trend * rng.normal(1, 0.05, len(days))
    orders = revenue / rng.normal(54, 2, len(days))
    signups = 900 * weekly * rng.normal(1, 0.06, len(days))
    signups[-10:-3] *= 0.7                                # a real drop in the last full week
    return pd.DataFrame({"date": days, "revenue": revenue, "orders": orders, "signups": signups})


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--input")
    p.add_argument("--date-col", default="date")
    p.add_argument("--metrics", nargs="+")
    p.add_argument("--period", choices=["week", "month"], default="week")
    p.add_argument("--agg", choices=["sum", "mean"], default="sum")
    p.add_argument("--trailing", type=int, default=4, help="Trailing periods for average and anomaly z-score")
    p.add_argument("--targets", nargs="*", help="metric=value pairs")
    a = p.parse_args()

    if a.input:
        df, metrics = load(a.input), a.metrics
    else:
        print("DEMO: weekly KPI table from synthetic daily data\n")
        df, metrics = demo(), ["revenue", "orders", "signups"]
        a.targets = a.targets or ["revenue=380000"]
    targets = {k: float(v) for k, v in (x.split("=") for x in (a.targets or []))}
    t, title, partial = compare(df, a.date_col, metrics, a.period, a.agg, a.trailing, targets)
    print(to_markdown(t, title, partial))


if __name__ == "__main__":
    sys.exit(main())
