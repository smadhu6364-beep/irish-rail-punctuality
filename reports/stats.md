# Statistical tests

Based on 16,598 train-station delays collected so far. Delay is minutes late, with early trains counted as 0. Intervals are 95% bootstrap confidence intervals for the mean.

**Coverage:** snapshots cover every hour from 06:00 to 23:59 (Irish time).

## Are DART trains more punctual than other trains?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| DART | 9128 | 5.00 | 4.89 to 5.12 | 67.1% |
| Intercity & Commuter | 7470 | 4.96 | 4.79 to 5.13 | 69.0% |

**Result:** DART trains are later, a small effect (r = -0.09, p = 3.21e-24).

## Is the weekday peak worse than other times?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Peak | 5535 | 5.06 | 4.90 to 5.24 | 66.5% |
| Off-peak | 11063 | 4.94 | 4.82 to 5.07 | 68.7% |

**Result:** Peak trains are later, a small effect (r = -0.05, p = 1.03e-08).

## Do weekends differ from weekdays?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Weekend | 3418 | 3.69 | 3.49 to 3.90 | 79.1% |
| Weekday | 13180 | 5.32 | 5.21 to 5.43 | 65.1% |

**Result:** Weekday trains are later, a small effect (r = 0.22, p = 5.08e-86).
