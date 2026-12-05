# Statistical tests

Based on 1,528 train-station delays collected so far. Delay is minutes late, with early trains counted as 0. Intervals are 95% bootstrap confidence intervals for the mean.

**Coverage warning:** no snapshots yet in these hours (Irish time): 09:00, 10:00, 16:00, 17:00, 18:00. Until every hour is covered, differences between groups may reflect when the data was sampled, not how the trains run.

## Are DART trains more punctual than other trains?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| DART | 846 | 16.26 | 9.23 to 24.87 | 58.9% |
| Intercity & Commuter | 682 | 22.23 | 11.60 to 34.96 | 65.0% |

**Result:** Intercity & Commuter trains are later, a small effect (r = -0.14, p = 2.85e-06).

## Is the weekday peak worse than other times?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Peak | 1 | 0.00 | 0.00 to 0.00 | 100.0% |
| Off-peak | 1527 | 18.94 | 12.40 to 26.47 | 61.6% |

**Result:** Not enough data yet (need 30 trains in each group).

## Do weekends differ from weekdays?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Weekend | 620 | 3.36 | 2.99 to 3.80 | 81.9% |
| Weekday | 908 | 29.55 | 18.59 to 41.97 | 47.7% |

**Result:** Weekday trains are later, a medium effect (r = 0.40, p = 7.55e-41).
