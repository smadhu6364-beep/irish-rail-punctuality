# Statistical tests

Based on 12,851 train-station delays collected so far. Delay is minutes late, with early trains counted as 0. Intervals are 95% bootstrap confidence intervals for the mean.

**Coverage:** snapshots cover every hour from 06:00 to 23:59 (Irish time).

## Are DART trains more punctual than other trains?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| DART | 7089 | 12.62 | 10.37 to 15.19 | 63.7% |
| Intercity & Commuter | 5762 | 14.76 | 11.95 to 17.82 | 67.4% |

**Result:** Intercity & Commuter trains are later, a small effect (r = -0.11, p = 3.47e-28).

## Is the weekday peak worse than other times?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Peak | 3934 | 5.27 | 5.08 to 5.47 | 63.4% |
| Off-peak | 8917 | 17.25 | 14.66 to 20.03 | 66.2% |

**Result:** Off-peak trains are later, a small effect (r = -0.05, p = 2.52e-06).

## Do weekends differ from weekdays?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Weekend | 2847 | 17.98 | 12.99 to 23.50 | 77.4% |
| Weekday | 10004 | 12.33 | 10.47 to 14.29 | 61.9% |

**Result:** Weekend trains are later, a small effect (r = 0.23, p = 2.49e-79).
