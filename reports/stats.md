# Statistical tests

Based on 22,486 train-station delays collected so far. Delay is minutes late, with early trains counted as 0. Intervals are 95% bootstrap confidence intervals for the mean.

**Coverage:** snapshots cover every hour from 06:00 to 23:59 (Irish time).

## Are DART trains more punctual than other trains?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| DART | 12512 | 4.34 | 4.25 to 4.43 | 72.5% |
| Intercity & Commuter | 9974 | 4.52 | 4.39 to 4.66 | 71.8% |

**Result:** Intercity & Commuter trains are later, a small effect (r = -0.05, p = 1.37e-10).

## Is the weekday peak worse than other times?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Peak | 7218 | 4.47 | 4.34 to 4.61 | 71.3% |
| Off-peak | 15268 | 4.39 | 4.29 to 4.49 | 72.7% |

**Result:** Peak trains are later, a small effect (r = -0.05, p = 3.69e-11).

## Do weekends differ from weekdays?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Weekend | 4080 | 3.67 | 3.49 to 3.85 | 79.0% |
| Weekday | 18406 | 4.58 | 4.50 to 4.67 | 70.7% |

**Result:** Weekday trains are later, a small effect (r = 0.12, p = 2.21e-34).
