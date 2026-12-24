# Statistical tests

Based on 17,912 train-station delays collected so far. Delay is minutes late, with early trains counted as 0. Intervals are 95% bootstrap confidence intervals for the mean.

**Coverage:** snapshots cover every hour from 06:00 to 23:59 (Irish time).

## Are DART trains more punctual than other trains?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| DART | 9893 | 4.96 | 4.85 to 5.07 | 67.7% |
| Intercity & Commuter | 8019 | 4.87 | 4.72 to 5.03 | 69.5% |

**Result:** DART trains are later, a small effect (r = -0.09, p = 2.22e-24).

## Is the weekday peak worse than other times?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Peak | 5808 | 4.99 | 4.83 to 5.15 | 67.1% |
| Off-peak | 12104 | 4.89 | 4.78 to 5.01 | 69.1% |

**Result:** Peak trains are later, a small effect (r = -0.05, p = 1.32e-08).

## Do weekends differ from weekdays?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Weekend | 3418 | 3.69 | 3.50 to 3.90 | 79.1% |
| Weekday | 14494 | 5.21 | 5.11 to 5.31 | 66.0% |

**Result:** Weekday trains are later, a small effect (r = 0.20, p = 2.4e-75).
