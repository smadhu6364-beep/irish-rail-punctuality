# Statistical tests

Based on 902 train-station delays collected so far. Delay is minutes late, with early trains counted as 0. Intervals are 95% bootstrap confidence intervals for the mean.

**Coverage warning:** no snapshots yet in these hours (Irish time): 06:00, 07:00, 08:00, 09:00, 10:00, 15:00, 16:00, 17:00, 18:00. Until every hour is covered, differences between groups may reflect when the data was sampled, not how the trains run.

## Are DART trains more punctual than other trains?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| DART | 479 | 7.78 | 7.18 to 8.42 | 46.1% |
| Intercity & Commuter | 423 | 5.88 | 5.22 to 6.58 | 59.1% |

**Result:** DART trains are later, a small effect (r = -0.21, p = 6.23e-08).

## Is the weekday peak worse than other times?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Peak | 1 | 0.00 | 0.00 to 0.00 | 100.0% |
| Off-peak | 901 | 6.90 | 6.44 to 7.38 | 52.2% |

**Result:** Not enough data yet (need 30 trains in each group).

## Do weekends differ from weekdays?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Weekend | 206 | 4.11 | 3.32 to 4.97 | 74.3% |
| Weekday | 696 | 7.72 | 7.18 to 8.27 | 45.7% |

**Result:** Weekday trains are later, a medium effect (r = 0.35, p = 1.09e-14).
