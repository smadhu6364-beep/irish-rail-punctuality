# Statistical tests

Based on 6,721 train-station delays collected so far. Delay is minutes late, with early trains counted as 0. Intervals are 95% bootstrap confidence intervals for the mean.

**Coverage:** snapshots cover every hour from 06:00 to 23:59 (Irish time).

## Are DART trains more punctual than other trains?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| DART | 3674 | 16.08 | 12.19 to 20.14 | 58.8% |
| Intercity & Commuter | 3047 | 16.26 | 11.93 to 20.86 | 67.7% |

**Result:** Intercity & Commuter trains are later, a small effect (r = -0.17, p = 5.44e-35).

## Is the weekday peak worse than other times?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Peak | 1850 | 4.89 | 4.68 to 5.11 | 65.6% |
| Off-peak | 4871 | 20.44 | 16.54 to 24.57 | 61.8% |

**Result:** No clear difference (p >= 0.05).

## Do weekends differ from weekdays?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Weekend | 1836 | 18.71 | 12.42 to 25.70 | 75.1% |
| Weekday | 4885 | 15.20 | 12.20 to 18.43 | 58.3% |

**Result:** Weekend trains are later, a small effect (r = 0.23, p = 2.22e-48).
