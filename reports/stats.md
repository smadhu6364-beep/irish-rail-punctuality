# Statistical tests

Based on 20,091 train-station delays collected so far. Delay is minutes late, with early trains counted as 0. Intervals are 95% bootstrap confidence intervals for the mean.

**Coverage:** snapshots cover every hour from 06:00 to 23:59 (Irish time).

## Are DART trains more punctual than other trains?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| DART | 11163 | 4.64 | 4.54 to 4.74 | 70.1% |
| Intercity & Commuter | 8928 | 4.70 | 4.55 to 4.85 | 70.6% |

**Result:** Intercity & Commuter trains are later, a small effect (r = -0.07, p = 7.52e-17).

## Is the weekday peak worse than other times?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Peak | 6388 | 4.71 | 4.56 to 4.86 | 69.5% |
| Off-peak | 13703 | 4.65 | 4.55 to 4.76 | 70.8% |

**Result:** Peak trains are later, a small effect (r = -0.05, p = 1.08e-07).

## Do weekends differ from weekdays?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Weekend | 4080 | 3.67 | 3.49 to 3.84 | 79.0% |
| Weekday | 16011 | 4.92 | 4.83 to 5.02 | 68.1% |

**Result:** Weekday trains are later, a small effect (r = 0.16, p = 2.67e-59).
