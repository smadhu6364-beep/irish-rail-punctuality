# Statistical tests

Based on 15,434 train-station delays collected so far. Delay is minutes late, with early trains counted as 0. Intervals are 95% bootstrap confidence intervals for the mean.

**Coverage:** snapshots cover every hour from 06:00 to 23:59 (Irish time).

## Are DART trains more punctual than other trains?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| DART | 8487 | 10.98 | 9.12 to 13.15 | 67.6% |
| Intercity & Commuter | 6947 | 12.83 | 10.34 to 15.52 | 69.3% |

**Result:** Intercity & Commuter trains are later, a small effect (r = -0.09, p = 6.96e-23).

## Is the weekday peak worse than other times?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Peak | 4983 | 4.85 | 4.69 to 5.03 | 67.1% |
| Off-peak | 10451 | 15.13 | 12.87 to 17.44 | 69.0% |

**Result:** Off-peak trains are later, a small effect (r = -0.05, p = 9.23e-08).

## Do weekends differ from weekdays?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Weekend | 3418 | 15.49 | 11.34 to 20.05 | 78.6% |
| Weekday | 12016 | 10.77 | 9.23 to 12.42 | 65.5% |

**Result:** Weekend trains are later, a small effect (r = 0.20, p = 4.51e-75).
