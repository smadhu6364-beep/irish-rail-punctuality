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

## Run it locally

```bash
pip install -r requirements.txt
python -m ingest.collect          # saves one snapshot to data/raw/
python -m pytest                  # runs the tests
```

## Data source

Irish Rail realtime API, http://api.irishrail.ie/realtime/ (free, no key needed).
