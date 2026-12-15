# Statistical tests

Based on 7,380 train-station delays collected so far. Delay is minutes late, with early trains counted as 0. Intervals are 95% bootstrap confidence intervals for the mean.

**Coverage:** snapshots cover every hour from 06:00 to 23:59 (Irish time).

## Are DART trains more punctual than other trains?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| DART | 4039 | 15.05 | 11.73 to 18.68 | 59.5% |
| Intercity & Commuter | 3341 | 15.27 | 11.28 to 19.43 | 67.3% |

**Result:** Intercity & Commuter trains are later, a small effect (r = -0.16, p = 2.54e-32).

## Is the weekday peak worse than other times?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Peak | 2194 | 4.98 | 4.77 to 5.18 | 64.6% |
| Off-peak | 5186 | 19.46 | 15.64 to 23.48 | 62.3% |

**Result:** No clear difference (p >= 0.05).

## Do weekends differ from weekdays?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Weekend | 1836 | 18.71 | 12.46 to 25.66 | 75.1% |
| Weekday | 5544 | 13.98 | 11.20 to 16.85 | 59.0% |

**Result:** Weekend trains are later, a small effect (r = 0.22, p = 4.23e-46).
