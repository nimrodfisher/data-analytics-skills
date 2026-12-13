"""
Experiment sample size, duration, and minimum detectable effect (MDE) calculator.

Stdlib only (statistics.NormalDist). Two-sided z-test approximation.

Modes:
  proportion  conversion-type metrics (baseline rate, e.g. 0.042)
  mean        continuous metrics (baseline mean + standard deviation)

Directions:
  default     given an MDE -> required users per variant and test duration
  --days N    given a duration -> smallest detectable effect (MDE)

Usage:
    python sample_size_calculator.py                                   # demo
    python sample_size_calculator.py --baseline 0.042 --mde 0.05 --daily-traffic 8000
    python sample_size_calculator.py --metric mean --baseline 54.0 --std 61.0 --mde 0.03 --daily-traffic 3000
    python sample_size_calculator.py --baseline 0.042 --daily-traffic 8000 --days 14
    python sample_size_calculator.py --baseline 0.042 --mde 0.05 --daily-traffic 8000 --variants 3

--mde is RELATIVE (0.05 = +5% lift). Use --absolute for an absolute MDE.
"""

import argparse
import math
from statistics import NormalDist

Z = NormalDist().inv_cdf


def _z(alpha: float, power: float, comparisons: int) -> float:
    a = alpha / comparisons  # Bonferroni across treatment-vs-control comparisons
    return Z(1 - a / 2) + Z(power)


def n_per_variant(metric, baseline, mde_abs, std=None, alpha=0.05, power=0.8, comparisons=1):
    z = _z(alpha, power, comparisons)
    if metric == "proportion":
        p1, p2 = baseline, baseline + mde_abs
        if not 0 < p2 < 1:
            raise ValueError("baseline + MDE must stay between 0 and 1")
        var = p1 * (1 - p1) + p2 * (1 - p2)
    else:
        var = 2 * std ** 2
    return math.ceil(z ** 2 * var / mde_abs ** 2)


def mde_for_n(metric, baseline, n, std=None, alpha=0.05, power=0.8, comparisons=1):
    z = _z(alpha, power, comparisons)
    if metric == "proportion":
        # iterate: variance depends on p2
        d = z * math.sqrt(2 * baseline * (1 - baseline) / n)
        for _ in range(20):
            p2 = min(baseline + d, 0.999999)
            d = z * math.sqrt((baseline * (1 - baseline) + p2 * (1 - p2)) / n)
        return d
    return z * math.sqrt(2 * std ** 2 / n)


def report(a) -> str:
    variants = a.variants
    comparisons = variants - 1
    share = a.traffic_share
    per_variant_daily = a.daily_traffic * share / variants if a.daily_traffic else None
    out = []
    if a.days:
        n = int(per_variant_daily * a.days)
        d = mde_for_n(a.metric, a.baseline, n, a.std, a.alpha, a.power, comparisons)
        out += [f"With {a.days} days at {a.daily_traffic:,.0f}/day ({share:.0%} in test, {variants} variants):",
                f"  users per variant : {n:,}",
                f"  smallest detectable effect: {d:+.4g} absolute ({d / a.baseline:+.1%} relative)",
                "  -> If the realistic lift is smaller than this, the test can't detect it. Run longer, "
                "pick a more sensitive metric, or reduce variance (CUPED)."]
        return "\n".join(out)

    mde_abs = a.mde if a.absolute else a.baseline * a.mde
    n = n_per_variant(a.metric, a.baseline, mde_abs, a.std, a.alpha, a.power, comparisons)
    out += [f"Metric: {a.metric}, baseline {a.baseline:g}" + (f", std {a.std:g}" if a.std else ""),
            f"MDE: {mde_abs:+.4g} absolute ({mde_abs / a.baseline:+.1%} relative); alpha {a.alpha}, power {a.power:.0%}"
            + (f", Bonferroni over {comparisons} comparisons" if comparisons > 1 else ""),
            f"  users per variant : {n:,}",
            f"  total users       : {n * variants:,}"]
    if per_variant_daily:
        raw_days = math.ceil(n / per_variant_daily)
        weeks = max(1, math.ceil(raw_days / 7))
        out += [f"  duration          : {raw_days} days -> run {weeks * 7} days ({weeks} full week(s) to cover weekly cycles)"]
        if weeks * 7 > 42:
            out.append("  WARNING: > 6 weeks. Novelty decay, cookie churn, and seasonality make long tests unreliable. "
                       "Consider a larger MDE, a more sensitive metric, or more traffic.")
    return "\n".join(out)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--metric", choices=["proportion", "mean"], default="proportion")
    p.add_argument("--baseline", type=float, help="Baseline rate (proportion) or mean")
    p.add_argument("--std", type=float, help="Standard deviation (mean metrics)")
    p.add_argument("--mde", type=float, help="Minimum detectable effect, relative unless --absolute")
    p.add_argument("--absolute", action="store_true")
    p.add_argument("--alpha", type=float, default=0.05)
    p.add_argument("--power", type=float, default=0.8)
    p.add_argument("--variants", type=int, default=2, help="Total arms including control")
    p.add_argument("--daily-traffic", type=float, help="Eligible users per day")
    p.add_argument("--traffic-share", type=float, default=1.0, help="Share of eligible traffic in the test (0-1)")
    p.add_argument("--days", type=int, help="Fixed duration: compute MDE instead of sample size")
    a = p.parse_args()

    if a.baseline is None:
        print("DEMO 1: checkout conversion 4.2%, want to detect +5% relative lift, 8,000 users/day\n")
        print(report(p.parse_args(["--baseline", "0.042", "--mde", "0.05", "--daily-traffic", "8000"])))
        print("\nDEMO 2: same test, but we only have 14 days. What can we detect?\n")
        print(report(p.parse_args(["--baseline", "0.042", "--daily-traffic", "8000", "--days", "14"])))
        print("\nDEMO 3: average order value $54 (std $61), detect +3%, 3,000 buyers/day\n")
        print(report(p.parse_args(["--metric", "mean", "--baseline", "54", "--std", "61", "--mde", "0.03",
                                   "--daily-traffic", "3000"])))
        return
    if a.metric == "mean" and not a.std:
        p.error("--std is required for mean metrics")
    if not a.days and a.mde is None:
        p.error("Provide --mde (sample size) or --days with --daily-traffic (MDE)")
    if a.days and not a.daily_traffic:
        p.error("--days requires --daily-traffic")
    print(report(a))


if __name__ == "__main__":
    main()
