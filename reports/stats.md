# Statistical tests

Based on 506 train-station delays collected so far. Delay is minutes late, with early trains counted as 0. Intervals are 95% bootstrap confidence intervals for the mean.

## Are DART trains more punctual than other trains?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| DART | 220 | 6.47 | 5.65 to 7.29 | 53.2% |
| Other trains | 286 | 4.43 | 3.80 to 5.15 | 67.1% |

**Result:** DART trains are later, a small effect (r = -0.21, p = 4.2e-05).

## Is the weekday peak worse than other times?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Peak | 1 | 0.00 | 0.00 to 0.00 | 100.0% |
| Off-peak | 505 | 5.33 | 4.80 to 5.88 | 61.0% |

**Result:** Not enough data yet (need 30 trains in each group).

## Do weekends differ from weekdays?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Weekend | 206 | 4.11 | 3.34 to 4.97 | 74.3% |
| Weekday | 300 | 6.15 | 5.49 to 6.83 | 52.0% |

**Result:** Weekday trains are later, a small effect (r = 0.23, p = 1.21e-05).
