# Statistical tests

Based on 5,631 train-station delays collected so far. Delay is minutes late, with early trains counted as 0. Intervals are 95% bootstrap confidence intervals for the mean.

**Coverage:** snapshots cover every hour from 06:00 to 23:59 (Irish time).

## Are DART trains more punctual than other trains?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| DART | 3078 | 14.71 | 11.01 to 18.73 | 56.3% |
| Intercity & Commuter | 2553 | 13.61 | 9.72 to 18.15 | 66.3% |

**Result:** DART trains are later, a small effect (r = -0.19, p = 6.66e-34).

## Is the weekday peak worse than other times?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Peak | 1495 | 5.24 | 4.98 to 5.49 | 62.7% |
| Off-peak | 4136 | 17.45 | 13.79 to 21.51 | 60.2% |

**Result:** No clear difference (p >= 0.05).

## Do weekends differ from weekdays?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Weekend | 1404 | 23.21 | 14.83 to 32.41 | 76.4% |
| Weekday | 4227 | 11.22 | 8.88 to 14.01 | 55.7% |

**Result:** Weekend trains are later, a small effect (r = 0.27, p = 2.3e-52).
