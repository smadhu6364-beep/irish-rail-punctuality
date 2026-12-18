# Statistical tests

Based on 10,910 train-station delays collected so far. Delay is minutes late, with early trains counted as 0. Intervals are 95% bootstrap confidence intervals for the mean.

**Coverage:** snapshots cover every hour from 06:00 to 23:59 (Irish time).

## Are DART trains more punctual than other trains?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| DART | 5975 | 11.84 | 9.61 to 14.35 | 60.5% |
| Intercity & Commuter | 4935 | 12.19 | 9.49 to 14.98 | 66.4% |

**Result:** Intercity & Commuter trains are later, a small effect (r = -0.13, p = 1.14e-33).

## Is the weekday peak worse than other times?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Peak | 3616 | 5.34 | 5.14 to 5.56 | 62.6% |
| Off-peak | 7294 | 15.29 | 12.69 to 18.16 | 63.5% |

**Result:** No clear difference (p >= 0.05).

## Do weekends differ from weekdays?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Weekend | 1836 | 18.71 | 12.38 to 25.69 | 75.1% |
| Weekday | 9074 | 10.63 | 8.96 to 12.39 | 60.8% |

**Result:** Weekend trains are later, a small effect (r = 0.20, p = 2.06e-42).
