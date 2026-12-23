# Irish Rail punctuality pipeline

How late are Irish trains, where, and when? This project collects live train data from the Irish Rail realtime API every 15 minutes, models it with SQL, and tests what actually drives delays.

## Why

Irish Rail publishes live departure boards but no open history of delays. This pipeline builds that history itself, so the questions can be answered with evidence instead of anecdotes:

- Which stations and lines are most often late?
- Are DART trains more punctual than Intercity and Commuter trains?
- Is the morning peak worse than the rest of the day?
- Do weekends behave differently from weekdays?

## How it works

| Stage | Tool | What it does |
|---|---|---|
| Collect | Python + GitHub Actions (every 15 min) | Calls the Irish Rail API for 14 busy stations and saves each snapshot as a CSV file |
| Model | DuckDB + dbt (SQL) | Cleans the snapshots and keeps one final delay per train per station |
| Test | Python (scipy) | Compares delay groups with confidence intervals and significance tests |
| Show | Dashboard | Charts that update as new data arrives |

## Status

- [x] Phase 1: collector and scheduled GitHub Action
- [x] Phase 2: SQL models in dbt
- [x] Phase 3: statistical tests
- [x] Phase 4: dashboard

**Live dashboard:** https://madhu.is-a.dev/irish-rail-punctuality/ (rebuilt every morning)

## SQL models (dbt + DuckDB)

| Layer | Model | What it does |
|---|---|---|
| Staging | `stg_snapshots` | Reads every snapshot CSV, fixes types, and turns "00:00" placeholder times into blanks |
| Intermediate | `int_train_station_final` | Keeps the last delay seen for each train at each station, using `row_number()` over a window. Trains still waiting at their origin ("No Information") always report 0 minutes late, so they are left out |
| Marts | `fct_train_delays` | Adds hour, weekday, peak and on-time flags (within 5 and 10 minutes) |
| Marts | `agg_station_punctuality` | Average, median and 90th percentile delay, and share on time, by station and train type |

Every model has dbt tests (not null, accepted values, one row per train per station per day). They run in GitHub Actions every morning on all data collected so far.

```bash
pip install -r requirements-models.txt
cd transform
dbt build --profiles-dir .
```

## Statistical tests

`analysis/stats.py` answers three questions by comparing two groups of trains each time:

| Question | Groups |
|---|---|
| Are DART trains more punctual? | DART vs all other trains |
| Is the weekday peak worse? | 07:00 to 09:59 and 16:00 to 18:59 on weekdays vs other times |
| Do weekends differ? | Saturday and Sunday vs weekdays |

Delays are skewed (most trains are on time, a few are very late), so each comparison uses:

- a **Mann-Whitney U test** instead of a t-test,
- a **95% bootstrap confidence interval** for each group's mean delay,
- a **rank-biserial effect size**, so a tiny but significant gap is not oversold,
- a minimum of 30 trains per group before any test is run.

Latest results: [reports/stats.md](reports/stats.md).

## Data quality fix (23 Dec 2026)

**Problem.** For trains running around midnight, the Irish Rail API sometimes compares times on the wrong day and reports `Late` as about +1440 minutes (e.g. 1441 = really 1 minute late), and in 3 snapshots about -1440 (e.g. -1437 = really 3 minutes late). Only 75 of 16,618 final train-station rows (0.45%) were affected, but each one counted as a 24-hour delay, so they roughly doubled every mean.

**How it was found.** The mean delay (about 11 min) was far above the median and the 90th percentile. Looking at the raw `Late` values showed a cluster at 1437 to 1470 and nothing between 445 and 1406.

**Fix.** In `stg_snapshots`, any `|Late| >= 1380` (23 hours) is shifted back by one day (1440 min); the raw value is kept as `late_min_raw`. A dbt test (`transform/tests/assert_final_late_min_plausible.sql`) now fails the build if any final delay is outside -240 to 600 minutes.

**Before and after (same data, 16,618 train-station rows, 28 Nov to 23 Dec 2026):**

| Mean delay (min, early = 0) | Before | After |
|---|---|---|
| All trains | 11.48 | 4.98 |
| DART | 10.68 | 5.00 |
| Intercity & Commuter | 12.45 | 4.95 |
| Weekend | 15.48 | 3.69 |
| Weekday | 10.44 | 5.31 |

**What changed in the findings.** Before the fix the report said weekend trains were later. That was the bug: late-night weekend services picked up more rollover rows. After the fix the opposite holds: weekend trains are **less** late (3.7 vs 5.3 min mean, 79% vs 65% on time within 5 min). The peak vs off-peak result also flipped (peak is now slightly later, as expected), and DART vs Intercity & Commuter means are now almost equal (5.0 vs 5.0 min); the significant test reflects small differences in the distribution, not a large gap.

Lesson: check the tail of the raw data before trusting a mean.

## Run it locally

```bash
pip install -r requirements.txt
python -m ingest.collect          # saves one snapshot to data/raw/
python -m pytest                  # runs the tests
```

## Data source

Irish Rail realtime API, http://api.irishrail.ie/realtime/ (free, no key needed).
