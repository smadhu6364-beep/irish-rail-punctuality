# Statistical tests

Based on 21,004 train-station delays collected so far. Delay is minutes late, with early trains counted as 0. Intervals are 95% bootstrap confidence intervals for the mean.

**Coverage:** snapshots cover every hour from 06:00 to 23:59 (Irish time).

## Are DART trains more punctual than other trains?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| DART | 11671 | 4.52 | 4.42 to 4.62 | 71.1% |
| Intercity & Commuter | 9333 | 4.60 | 4.46 to 4.74 | 71.3% |

**Result:** Intercity & Commuter trains are later, a small effect (r = -0.06, p = 1.79e-15).

## Is the weekday peak worse than other times?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Peak | 6692 | 4.62 | 4.48 to 4.77 | 70.1% |
| Off-peak | 14312 | 4.52 | 4.42 to 4.62 | 71.7% |

**Result:** Peak trains are later, a small effect (r = -0.05, p = 3.81e-10).

## Do weekends differ from weekdays?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Weekend | 4080 | 3.67 | 3.49 to 3.85 | 79.0% |
| Weekday | 16924 | 4.77 | 4.68 to 4.86 | 69.3% |

**Result:** Weekday trains are later, a small effect (r = 0.14, p = 5.7e-47).
