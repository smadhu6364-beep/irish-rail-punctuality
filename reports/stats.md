# Statistical tests

Based on 18,238 train-station delays collected so far. Delay is minutes late, with early trains counted as 0. Intervals are 95% bootstrap confidence intervals for the mean.

**Coverage:** snapshots cover every hour from 06:00 to 23:59 (Irish time).

## Are DART trains more punctual than other trains?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| DART | 10077 | 4.91 | 4.80 to 5.02 | 68.0% |
| Intercity & Commuter | 8161 | 4.86 | 4.71 to 5.02 | 69.5% |

**Result:** DART trains are later, a small effect (r = -0.08, p = 9.68e-22).

## Is the weekday peak worse than other times?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Peak | 5945 | 4.93 | 4.78 to 5.09 | 67.6% |
| Off-peak | 12293 | 4.87 | 4.76 to 4.98 | 69.2% |

**Result:** Peak trains are later, a small effect (r = -0.05, p = 1.45e-07).

## Do weekends differ from weekdays?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Weekend | 3418 | 3.69 | 3.49 to 3.90 | 79.1% |
| Weekday | 14820 | 5.17 | 5.06 to 5.27 | 66.3% |

**Result:** Weekday trains are later, a small effect (r = 0.20, p = 3.54e-72).
