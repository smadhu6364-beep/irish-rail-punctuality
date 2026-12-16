# Statistical tests

Based on 8,007 train-station delays collected so far. Delay is minutes late, with early trains counted as 0. Intervals are 95% bootstrap confidence intervals for the mean.

**Coverage:** snapshots cover every hour from 06:00 to 23:59 (Irish time).

## Are DART trains more punctual than other trains?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| DART | 4411 | 14.17 | 10.97 to 17.48 | 59.9% |
| Intercity & Commuter | 3596 | 14.45 | 10.88 to 18.57 | 67.9% |

**Result:** Intercity & Commuter trains are later, a small effect (r = -0.16, p = 6.02e-36).

## Is the weekday peak worse than other times?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Peak | 2350 | 4.95 | 4.77 to 5.15 | 64.5% |
| Off-peak | 5657 | 18.18 | 14.79 to 21.73 | 63.0% |

**Result:** No clear difference (p >= 0.05).

## Do weekends differ from weekdays?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Weekend | 1836 | 18.71 | 12.40 to 25.74 | 75.1% |
| Weekday | 6171 | 12.98 | 10.56 to 15.68 | 60.0% |

**Result:** Weekend trains are later, a small effect (r = 0.21, p = 9.4e-44).
