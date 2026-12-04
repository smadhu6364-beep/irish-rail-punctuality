# Statistical tests

Based on 761 train-station delays collected so far. Delay is minutes late, with early trains counted as 0. Intervals are 95% bootstrap confidence intervals for the mean.

## Are DART trains more punctual than other trains?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| DART | 372 | 7.84 | 7.13 to 8.54 | 45.4% |
| Other trains | 389 | 5.09 | 4.44 to 5.79 | 64.3% |

**Result:** DART trains are later, a small effect (r = -0.29, p = 1.76e-12).

## Is the weekday peak worse than other times?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Peak | 1 | 0.00 | 0.00 to 0.00 | 100.0% |
| Off-peak | 760 | 6.44 | 5.95 to 6.96 | 55.0% |

**Result:** Not enough data yet (need 30 trains in each group).

## Do weekends differ from weekdays?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Weekend | 206 | 4.11 | 3.33 to 4.96 | 74.3% |
| Weekday | 555 | 7.30 | 6.73 to 7.91 | 47.9% |

**Result:** Weekday trains are later, a medium effect (r = 0.33, p = 1.99e-12).
