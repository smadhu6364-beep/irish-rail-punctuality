# Statistical tests

Based on 955 train-station delays collected so far. Delay is minutes late, with early trains counted as 0. Intervals are 95% bootstrap confidence intervals for the mean.

**Coverage warning:** no snapshots yet in these hours (Irish time): 06:00, 07:00, 08:00, 09:00, 10:00, 15:00, 16:00, 17:00, 18:00. Until every hour is covered, differences between groups may reflect when the data was sampled, not how the trains run.

## Are DART trains more punctual than other trains?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| DART | 509 | 7.73 | 7.14 to 8.35 | 45.8% |
| Intercity & Commuter | 446 | 6.07 | 5.43 to 6.78 | 58.5% |

**Result:** DART trains are later, a small effect (r = -0.19, p = 3.84e-07).

## Is the weekday peak worse than other times?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Peak | 1 | 0.00 | 0.00 to 0.00 | 100.0% |
| Off-peak | 954 | 6.96 | 6.51 to 7.43 | 51.7% |

**Result:** Not enough data yet (need 30 trains in each group).

## Do weekends differ from weekdays?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Weekend | 206 | 4.11 | 3.33 to 4.99 | 74.3% |
| Weekday | 749 | 7.74 | 7.24 to 8.26 | 45.5% |

**Result:** Weekday trains are later, a medium effect (r = 0.35, p = 4.21e-15).
