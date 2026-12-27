# Statistical tests

Based on 18,415 train-station delays collected so far. Delay is minutes late, with early trains counted as 0. Intervals are 95% bootstrap confidence intervals for the mean.

**Coverage:** snapshots cover every hour from 06:00 to 23:59 (Irish time).

## Are DART trains more punctual than other trains?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| DART | 10171 | 4.89 | 4.78 to 5.00 | 68.2% |
| Intercity & Commuter | 8244 | 4.85 | 4.70 to 5.00 | 69.6% |

**Result:** DART trains are later, a small effect (r = -0.08, p = 8.3e-22).

## Is the weekday peak worse than other times?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Peak | 5945 | 4.93 | 4.78 to 5.09 | 67.6% |
| Off-peak | 12470 | 4.84 | 4.73 to 4.96 | 69.4% |

**Result:** Peak trains are later, a small effect (r = -0.05, p = 1.72e-08).

## Do weekends differ from weekdays?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Weekend | 3595 | 3.65 | 3.47 to 3.85 | 79.4% |
| Weekday | 14820 | 5.17 | 5.07 to 5.27 | 66.3% |

**Result:** Weekday trains are later, a small effect (r = 0.20, p = 4.85e-78).
