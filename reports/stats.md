# Statistical tests

Based on 21,930 train-station delays collected so far. Delay is minutes late, with early trains counted as 0. Intervals are 95% bootstrap confidence intervals for the mean.

**Coverage:** snapshots cover every hour from 06:00 to 23:59 (Irish time).

## Are DART trains more punctual than other trains?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| DART | 12193 | 4.40 | 4.31 to 4.49 | 72.0% |
| Intercity & Commuter | 9737 | 4.55 | 4.41 to 4.69 | 71.8% |

**Result:** Intercity & Commuter trains are later, a small effect (r = -0.05, p = 1.66e-12).

## Is the weekday peak worse than other times?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Peak | 7031 | 4.51 | 4.38 to 4.65 | 71.0% |
| Off-peak | 14899 | 4.44 | 4.34 to 4.55 | 72.3% |

**Result:** Peak trains are later, a small effect (r = -0.05, p = 3.45e-10).

## Do weekends differ from weekdays?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Weekend | 4080 | 3.67 | 3.49 to 3.85 | 79.0% |
| Weekday | 17850 | 4.65 | 4.56 to 4.74 | 70.3% |

**Result:** Weekday trains are later, a small effect (r = 0.13, p = 4.91e-38).
