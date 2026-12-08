# Statistical tests

Based on 3,950 train-station delays collected so far. Delay is minutes late, with early trains counted as 0. Intervals are 95% bootstrap confidence intervals for the mean.

**Coverage:** snapshots cover every hour from 06:00 to 23:59 (Irish time).

## Are DART trains more punctual than other trains?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| DART | 2133 | 18.17 | 12.85 to 24.11 | 56.7% |
| Intercity & Commuter | 1817 | 16.70 | 11.14 to 23.05 | 67.6% |

**Result:** DART trains are later, a small effect (r = -0.19, p = 1.32e-25).

## Is the weekday peak worse than other times?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Peak | 1091 | 5.79 | 5.49 to 6.11 | 57.8% |
| Off-peak | 2859 | 21.96 | 16.51 to 27.62 | 63.2% |

**Result:** Off-peak trains are later, a small effect (r = -0.09, p = 9.37e-06).

## Do weekends differ from weekdays?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Weekend | 1404 | 23.21 | 14.99 to 32.37 | 76.4% |
| Weekday | 2546 | 14.35 | 10.45 to 18.80 | 53.7% |

**Result:** Weekend trains are later, a small effect (r = 0.29, p = 8.73e-52).
