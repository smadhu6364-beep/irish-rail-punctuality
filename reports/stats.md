# Statistical tests

Based on 152 train-station delays collected so far. Delay is minutes late, with early trains counted as 0. Intervals are 95% bootstrap confidence intervals for the mean.

## Are DART trains more punctual than other trains?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| DART | 41 | 1.12 | 0.66 to 1.63 | 100.0% |
| Other trains | 111 | 5.30 | 4.05 to 6.71 | 66.7% |

**Result:** Other trains trains are later, a medium effect (r = 0.44, p = 2.11e-05).

## Is the weekday peak worse than other times?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Peak | 0 | n/a | n/a to n/a | n/a% |
| Off-peak | 152 | 4.17 | 3.22 to 5.22 | 75.7% |

**Result:** Not enough data yet (need 30 trains in each group).

## Do weekends differ from weekdays?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Weekend | 152 | 4.17 | 3.22 to 5.22 | 75.7% |
| Weekday | 0 | n/a | n/a to n/a | n/a% |

**Result:** Not enough data yet (need 30 trains in each group).
