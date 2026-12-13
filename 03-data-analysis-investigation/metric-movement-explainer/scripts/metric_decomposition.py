"""
Metric Decomposition: explain WHY a metric moved between two periods.

Two exact decompositions (segment contributions sum to the total change):

  rate   For ratio metrics (conversion, churn, AOV, CTR).
         Splits the change into MIX effect (segment weights shifted)
         and RATE effect (segment rates changed).
         Needs: numerator + denominator per segment.

  total  For additive metrics (revenue, orders).
         Splits the change into VOLUME effect (count changed)
         and VALUE effect (per-unit value changed).
         Needs: count + total value per segment.

Usage:
    python metric_decomposition.py                       # demo
    python metric_decomposition.py --input data.csv --mode rate \
        --period-col month --period-a 2026-10 --period-b 2026-11 \
        --segment-col channel --num-col conversions --den-col sessions
    python metric_decomposition.py --input data.csv --mode total \
        --period-col week --period-a W1 --period-b W2 \
        --segment-col region --num-col revenue --den-col orders

Input: CSV/Parquet/Excel in long format, one row per (period, segment), or
raw rows that get summed per (period, segment).
"""

import argparse
import sys

import pandas as pd


def load(path: str) -> pd.DataFrame:
    if path.endswith(".parquet"):
        return pd.read_parquet(path)
    if path.endswith((".xlsx", ".xls")):
        return pd.read_excel(path)
    return pd.read_csv(path)


def _prepare(df, period_col, a, b, segment_col, num_col, den_col):
    df = df.copy()
    df[period_col] = df[period_col].astype(str)
    g = (df[df[period_col].isin([str(a), str(b)])]
         .groupby([segment_col, period_col])[[num_col, den_col]].sum()
         .unstack(period_col).fillna(0))
    out = pd.DataFrame({
        "num_a": g[(num_col, str(a))], "num_b": g[(num_col, str(b))],
        "den_a": g[(den_col, str(a))], "den_b": g[(den_col, str(b))],
    })
    if out[["den_a", "den_b"]].sum().min() == 0:
        raise ValueError("A period has zero total denominator; check period values.")
    return out


def decompose_rate(seg: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Symmetric (midpoint) mix/rate decomposition of a ratio metric."""
    s = seg.copy()
    s["w_a"] = s.den_a / s.den_a.sum()
    s["w_b"] = s.den_b / s.den_b.sum()
    s["r_a"] = (s.num_a / s.den_a).where(s.den_a > 0)
    s["r_b"] = (s.num_b / s.den_b).where(s.den_b > 0)
    # New/vanished segments: use the observed rate on both sides
    s["r_a"] = s.r_a.fillna(s.r_b).fillna(0)
    s["r_b"] = s.r_b.fillna(s.r_a).fillna(0)
    rate_a = s.num_a.sum() / s.den_a.sum()
    rate_b = s.num_b.sum() / s.den_b.sum()
    # Centering on the overall rate leaves totals unchanged (weights sum to 1)
    # but makes segment mix effects readable: a growing below-average segment
    # gets a negative mix effect.
    r_mid = (rate_a + rate_b) / 2
    s["mix_effect"] = (s.w_b - s.w_a) * ((s.r_a + s.r_b) / 2 - r_mid)
    s["rate_effect"] = (s.r_b - s.r_a) * (s.w_a + s.w_b) / 2
    s["total_effect"] = s.mix_effect + s.rate_effect
    summary = {"metric_a": rate_a, "metric_b": rate_b, "change": rate_b - rate_a,
               "mix_effect": s.mix_effect.sum(), "rate_effect": s.rate_effect.sum()}
    cols = ["w_a", "w_b", "r_a", "r_b", "mix_effect", "rate_effect", "total_effect"]
    return s[cols].sort_values("total_effect", key=abs, ascending=False), summary


def decompose_total(seg: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Symmetric volume/value decomposition: total = count x value-per-unit."""
    s = seg.copy()
    s["v_a"] = (s.num_a / s.den_a).where(s.den_a > 0)
    s["v_b"] = (s.num_b / s.den_b).where(s.den_b > 0)
    s["v_a"] = s.v_a.fillna(s.v_b).fillna(0)
    s["v_b"] = s.v_b.fillna(s.v_a).fillna(0)
    s["volume_effect"] = (s.den_b - s.den_a) * (s.v_a + s.v_b) / 2
    s["value_effect"] = (s.v_b - s.v_a) * (s.den_a + s.den_b) / 2
    s["total_effect"] = s.volume_effect + s.value_effect
    summary = {"metric_a": s.num_a.sum(), "metric_b": s.num_b.sum(),
               "change": s.num_b.sum() - s.num_a.sum(),
               "volume_effect": s.volume_effect.sum(), "value_effect": s.value_effect.sum()}
    cols = ["den_a", "den_b", "v_a", "v_b", "volume_effect", "value_effect", "total_effect"]
    return s[cols].sort_values("total_effect", key=abs, ascending=False), summary


def _f(x: float, sign: bool = False) -> str:
    s = "+" if sign else ""
    return f"{x:{s},.0f}" if abs(x) >= 1000 else f"{x:{s}.4g}"


def report(table: pd.DataFrame, summary: dict, mode: str) -> str:
    ch = summary["change"]
    lines = [f"Metric: {_f(summary['metric_a'])} -> {_f(summary['metric_b'])}  (change {_f(ch, True)}"
             + (f", {ch / summary['metric_a']:+.1%}" if summary["metric_a"] else "") + ")"]
    parts = ("mix_effect", "rate_effect") if mode == "rate" else ("volume_effect", "value_effect")
    for p in parts:
        share = summary[p] / ch if ch else float("nan")
        lines.append(f"  {p:<14} {_f(summary[p], True)}" + (f"  ({share:.0%} of change)" if ch else ""))
    t = table.copy()
    t["share_of_change"] = t.total_effect / ch if ch else float("nan")
    lines.append("\nTop contributors (sorted by |total_effect|):")
    lines.append(t.head(10).to_string(float_format=lambda x: f"{x:.4g}"))
    if not ch:
        lines.append("\nHeadline: no net change; segment movements offset each other (see table).")
        return "\n".join(lines)
    top = t.iloc[0]
    driver = parts[0] if abs(top[parts[0]]) > abs(top[parts[1]]) else parts[1]
    lines.append(f"\nHeadline: '{t.index[0]}' explains {top.share_of_change:.0%} of the change,"
                 f" mostly via {driver.replace('_', ' ')}.")
    return "\n".join(lines)


def demo() -> None:
    # Conversion "dropped", but each channel's rate barely moved:
    # traffic shifted toward low-converting paid social (a mix effect).
    df = pd.DataFrame({
        "month": ["2026-10"] * 3 + ["2026-11"] * 3,
        "channel": ["organic", "email", "paid_social"] * 2,
        "sessions": [50_000, 10_000, 15_000, 48_000, 10_500, 40_000],
        "conversions": [2_000, 800, 300, 1_900, 830, 760],
    })
    print("DEMO: why did conversion rate drop from Oct to Nov?\n")
    seg = _prepare(df, "month", "2026-10", "2026-11", "channel", "conversions", "sessions")
    print(report(*decompose_rate(seg), mode="rate"))


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--input")
    p.add_argument("--mode", choices=["rate", "total"], default="rate")
    p.add_argument("--period-col")
    p.add_argument("--period-a")
    p.add_argument("--period-b")
    p.add_argument("--segment-col")
    p.add_argument("--num-col", help="rate: numerator (e.g. conversions); total: total value (e.g. revenue)")
    p.add_argument("--den-col", help="rate: denominator (e.g. sessions); total: count (e.g. orders)")
    p.add_argument("--save", help="Optional CSV path for the contribution table")
    args = p.parse_args()
    if not args.input:
        demo()
        return
    seg = _prepare(load(args.input), args.period_col, args.period_a, args.period_b,
                   args.segment_col, args.num_col, args.den_col)
    table, summary = (decompose_rate if args.mode == "rate" else decompose_total)(seg)
    print(report(table, summary, args.mode))
    if args.save:
        table.to_csv(args.save)
        print(f"\nSaved contribution table to {args.save}")


if __name__ == "__main__":
    sys.exit(main())
