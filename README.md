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
- [ ] Phase 2: SQL models in dbt
- [ ] Phase 3: statistical tests
- [ ] Phase 4: dashboard

## Run it locally

```bash
pip install -r requirements.txt
python -m ingest.collect          # saves one snapshot to data/raw/
python -m pytest                  # runs the tests
```

## Data source

Irish Rail realtime API, http://api.irishrail.ie/realtime/ (free, no key needed).
