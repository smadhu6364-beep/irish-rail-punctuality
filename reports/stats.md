# Statistical tests

Based on 4,881 train-station delays collected so far. Delay is minutes late, with early trains counted as 0. Intervals are 95% bootstrap confidence intervals for the mean.

**Coverage:** snapshots cover every hour from 06:00 to 23:59 (Irish time).

## Are DART trains more punctual than other trains?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| DART | 2621 | 15.87 | 11.53 to 20.78 | 57.5% |
| Intercity & Commuter | 2260 | 14.46 | 9.98 to 19.72 | 66.8% |

**Result:** DART trains are later, a small effect (r = -0.18, p = 1.6e-26).

## Is the weekday peak worse than other times?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Peak | 1452 | 5.25 | 5.00 to 5.51 | 62.5% |
| Off-peak | 3429 | 19.43 | 15.11 to 24.47 | 61.5% |

**Result:** No clear difference (p >= 0.05).

## Do weekends differ from weekdays?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Weekend | 1404 | 23.21 | 15.21 to 32.38 | 76.4% |
| Weekday | 3477 | 11.99 | 9.15 to 15.25 | 55.9% |

**Result:** Weekend trains are later, a small effect (r = 0.27, p = 2.14e-48).
