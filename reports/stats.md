# Statistical tests

Based on 364 train-station delays collected so far. Delay is minutes late, with early trains counted as 0. Intervals are 95% bootstrap confidence intervals for the mean.

## Are DART trains more punctual than other trains?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| DART | 139 | 5.94 | 4.91 to 6.99 | 59.7% |
| Other trains | 225 | 4.71 | 3.94 to 5.55 | 67.1% |

**Result:** DART trains are later, a small effect (r = -0.14, p = 0.0275).

## Is the weekday peak worse than other times?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Peak | 1 | 0.00 | 0.00 to 0.00 | 100.0% |
| Off-peak | 363 | 5.20 | 4.56 to 5.87 | 64.2% |

**Result:** Not enough data yet (need 30 trains in each group).

## Do weekends differ from weekdays?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Weekend | 206 | 4.11 | 3.31 to 4.99 | 74.3% |
| Weekday | 158 | 6.58 | 5.61 to 7.60 | 51.3% |

**Result:** Weekday trains are later, a small effect (r = 0.25, p = 3.15e-05).
