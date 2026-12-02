# Statistical tests

Based on 395 train-station delays collected so far. Delay is minutes late, with early trains counted as 0. Intervals are 95% bootstrap confidence intervals for the mean.

## Are DART trains more punctual than other trains?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| DART | 156 | 5.63 | 4.71 to 6.64 | 60.9% |
| Other trains | 239 | 4.60 | 3.84 to 5.39 | 67.4% |

**Result:** DART trains are later, a small effect (r = -0.12, p = 0.0481).

## Is the weekday peak worse than other times?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Peak | 1 | 0.00 | 0.00 to 0.00 | 100.0% |
| Off-peak | 394 | 5.02 | 4.43 to 5.61 | 64.7% |

**Result:** Not enough data yet (need 30 trains in each group).

## Do weekends differ from weekdays?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Weekend | 206 | 4.11 | 3.32 to 4.99 | 74.3% |
| Weekday | 189 | 5.99 | 5.15 to 6.85 | 54.5% |

**Result:** Weekday trains are later, a small effect (r = 0.21, p = 0.000323).
