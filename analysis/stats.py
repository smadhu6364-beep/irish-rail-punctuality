"""Statistical tests on train delays.

Each question compares two groups of trains (for example DART against other
trains) and reports:

* the size of each group,
* the mean delay with a 95% bootstrap confidence interval,
* the share of trains on time (within 5 minutes),
* a Mann-Whitney U test, because delays are heavily skewed (most trains are
  on time, a few are very late), so a t-test on means would be misleading,
* an effect size (rank-biserial correlation), so a tiny but "significant"
  difference is not oversold.

A comparison is only reported when both groups have at least MIN_N trains.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import duckdb
import numpy as np
from scipy.stats import mannwhitneyu

DB = Path(__file__).resolve().parent.parent / "transform" / "irish_rail.duckdb"
MIN_N = 30
N_BOOT = 5000
SEED = 42


@dataclass
class Comparison:
    question: str
    group_a: str
    group_b: str
    n_a: int
    n_b: int
    mean_a: float
    mean_b: float
    ci_a: tuple[float, float]
    ci_b: tuple[float, float]
    on_time_a: float
    on_time_b: float
    p_value: float | None
    effect: float | None
    enough_data: bool


def bootstrap_ci(values: np.ndarray, n_boot: int = N_BOOT, seed: int = SEED) -> tuple[float, float]:
    """95% confidence interval for the mean, by resampling with replacement."""
    if len(values) == 0:
        return (float("nan"), float("nan"))
    rng = np.random.default_rng(seed)
    means = rng.choice(values, size=(n_boot, len(values)), replace=True).mean(axis=1)
    return (float(np.percentile(means, 2.5)), float(np.percentile(means, 97.5)))


def rank_biserial(u: float, n_a: int, n_b: int) -> float:
    """Effect size for Mann-Whitney U, from -1 to 1. Around 0.1 is small, 0.3 medium, 0.5 large."""
    return 1 - (2 * u) / (n_a * n_b)


def compare(question: str, a_name: str, a: np.ndarray, b_name: str, b: np.ndarray) -> Comparison:
    enough = len(a) >= MIN_N and len(b) >= MIN_N
    p = effect = None
    if enough:
        u, p = mannwhitneyu(a, b, alternative="two-sided")
        effect = rank_biserial(u, len(a), len(b))
    return Comparison(
        question=question,
        group_a=a_name,
        group_b=b_name,
        n_a=len(a),
        n_b=len(b),
        mean_a=float(a.mean()) if len(a) else float("nan"),
        mean_b=float(b.mean()) if len(b) else float("nan"),
        ci_a=bootstrap_ci(a),
        ci_b=bootstrap_ci(b),
        on_time_a=float((a <= 5).mean() * 100) if len(a) else float("nan"),
        on_time_b=float((b <= 5).mean() * 100) if len(b) else float("nan"),
        p_value=None if p is None else float(p),
        effect=effect,
        enough_data=enough,
    )


def load_delays(db: Path = DB) -> "duckdb.DuckDBPyRelation":
    con = duckdb.connect(str(db), read_only=True)
    return con.sql("select delay_min, train_type, is_peak, is_weekend, station_code from fct_train_delays").df()


def run(df) -> list[Comparison]:
    """The three questions in the README."""
    d = df["delay_min"].to_numpy(dtype=float)
    dart = (df["train_type"] == "DART").to_numpy()
    peak = df["is_peak"].astype(bool).to_numpy()
    weekend = df["is_weekend"].astype(bool).to_numpy()
    return [
        compare("Are DART trains more punctual than other trains?", "DART", d[dart], "Intercity & Commuter", d[~dart]),
        compare("Is the weekday peak worse than other times?", "Peak", d[peak], "Off-peak", d[~peak]),
        compare("Do weekends differ from weekdays?", "Weekend", d[weekend], "Weekday", d[~weekend]),
    ]


def verdict(c: Comparison) -> str:
    if not c.enough_data:
        return f"Not enough data yet (need {MIN_N} trains in each group)."
    if c.p_value >= 0.05:
        return "No clear difference (p >= 0.05)."
    worse = c.group_a if c.mean_a > c.mean_b else c.group_b
    size = abs(c.effect)
    label = "small" if size < 0.3 else "medium" if size < 0.5 else "large"
    return f"{worse} trains are later, a {label} effect (r = {c.effect:.2f}, p = {c.p_value:.3g})."


def _num(x: float, fmt: str = ".2f") -> str:
    return "n/a" if x != x else format(x, fmt)  # x != x is True only for NaN


def to_markdown(results: list[Comparison], n_total: int) -> str:
    lines = [
        "# Statistical tests",
        "",
        f"Based on {n_total:,} train-station delays collected so far. "
        "Delay is minutes late, with early trains counted as 0. "
        "Intervals are 95% bootstrap confidence intervals for the mean.",
        "",
    ]
    for c in results:
        lines += [
            f"## {c.question}",
            "",
            "| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |",
            "|---|---|---|---|---|",
            f"| {c.group_a} | {c.n_a} | {_num(c.mean_a)} | {_num(c.ci_a[0])} to {_num(c.ci_a[1])} | {_num(c.on_time_a, '.1f')}% |",
            f"| {c.group_b} | {c.n_b} | {_num(c.mean_b)} | {_num(c.ci_b[0])} to {_num(c.ci_b[1])} | {_num(c.on_time_b, '.1f')}% |",
            "",
            f"**Result:** {verdict(c)}",
            "",
        ]
    return "\n".join(lines)


def coverage_note(db: Path = DB) -> str:
    """Say which hours of the day the snapshots actually cover.

    If some hours were never sampled, group differences can come from *when*
    we looked rather than from the trains, so the report must say so.
    """
    con = duckdb.connect(str(db), read_only=True)
    hours = {
        int(h) for (h,) in con.sql(
            "select distinct hour(snapshot_at at time zone 'Europe/Dublin') from stg_snapshots"
        ).fetchall()
    }
    missing = sorted(set(range(6, 24)) - hours)
    if not missing:
        return "**Coverage:** snapshots cover every hour from 06:00 to 23:59 (Irish time)."
    gaps = ", ".join(f"{h:02d}:00" for h in missing)
    return (
        f"**Coverage warning:** no snapshots yet in these hours (Irish time): {gaps}. "
        "Until every hour is covered, differences between groups may reflect when "
        "the data was sampled, not how the trains run."
    )


def main() -> None:
    df = load_delays()
    results = run(df)
    out = Path(__file__).resolve().parent.parent / "reports" / "stats.md"
    out.parent.mkdir(exist_ok=True)
    md = to_markdown(results, len(df)).replace("\n\n## ", f"\n\n{coverage_note()}\n\n## ", 1)
    out.write_text(md, encoding="utf-8")
    print(f"Wrote {out} from {len(df)} rows")


if __name__ == "__main__":
    main()
