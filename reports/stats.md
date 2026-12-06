# Statistical tests

Based on 2,069 train-station delays collected so far. Delay is minutes late, with early trains counted as 0. Intervals are 95% bootstrap confidence intervals for the mean.

**Coverage warning:** no snapshots yet in these hours (Irish time): 09:00, 10:00. Until every hour is covered, differences between groups may reflect when the data was sampled, not how the trains run.

## Are DART trains more punctual than other trains?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| DART | 1155 | 28.09 | 18.57 to 39.16 | 60.5% |
| Intercity & Commuter | 914 | 28.54 | 17.50 to 41.07 | 67.0% |

**Result:** Intercity & Commuter trains are later, a small effect (r = -0.16, p = 3.5e-10).

## Is the weekday peak worse than other times?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Peak | 1 | 0.00 | 0.00 to 0.00 | 100.0% |
| Off-peak | 2068 | 28.30 | 20.82 to 36.57 | 63.3% |

**Result:** Not enough data yet (need 30 trains in each group).

## Do weekends differ from weekdays?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Weekend | 1161 | 27.30 | 17.40 to 38.39 | 75.6% |
| Weekday | 908 | 29.55 | 18.70 to 41.77 | 47.7% |

**Result:** Weekday trains are later, a medium effect (r = 0.33, p = 2.24e-38).
