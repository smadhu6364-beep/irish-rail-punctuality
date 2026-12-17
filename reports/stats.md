# Statistical tests

Based on 9,874 train-station delays collected so far. Delay is minutes late, with early trains counted as 0. Intervals are 95% bootstrap confidence intervals for the mean.

**Coverage:** snapshots cover every hour from 06:00 to 23:59 (Irish time).

## Are DART trains more punctual than other trains?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| DART | 5401 | 12.53 | 10.02 to 15.28 | 61.1% |
| Intercity & Commuter | 4473 | 12.52 | 9.59 to 15.74 | 67.8% |

**Result:** DART trains are later, a small effect (r = -0.15, p = 3.97e-39).

## Is the weekday peak worse than other times?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Peak | 3291 | 4.87 | 4.71 to 5.03 | 65.0% |
| Off-peak | 6583 | 16.36 | 13.45 to 19.47 | 63.7% |

**Result:** No clear difference (p >= 0.05).

## Do weekends differ from weekdays?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Weekend | 1836 | 18.71 | 12.47 to 25.73 | 75.1% |
| Weekday | 8038 | 11.12 | 9.24 to 13.16 | 61.6% |

**Result:** Weekend trains are later, a small effect (r = 0.19, p = 4.32e-38).
