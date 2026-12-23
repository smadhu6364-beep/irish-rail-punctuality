# Statistical tests

Based on 16,814 train-station delays collected so far. Delay is minutes late, with early trains counted as 0. Intervals are 95% bootstrap confidence intervals for the mean.

**Coverage:** snapshots cover every hour from 06:00 to 23:59 (Irish time).

## Are DART trains more punctual than other trains?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| DART | 9268 | 5.06 | 4.95 to 5.18 | 66.8% |
| Intercity & Commuter | 7546 | 4.93 | 4.77 to 5.10 | 69.2% |

**Result:** DART trains are later, a small effect (r = -0.10, p = 1e-27).

## Is the weekday peak worse than other times?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Peak | 5535 | 5.06 | 4.90 to 5.23 | 66.5% |
| Off-peak | 11279 | 4.97 | 4.85 to 5.09 | 68.5% |

**Result:** Peak trains are later, a small effect (r = -0.05, p = 4.81e-08).

## Do weekends differ from weekdays?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Weekend | 3418 | 3.69 | 3.49 to 3.91 | 79.1% |
| Weekday | 13396 | 5.33 | 5.22 to 5.45 | 65.0% |

**Result:** Weekday trains are later, a small effect (r = 0.22, p = 5.79e-87).
