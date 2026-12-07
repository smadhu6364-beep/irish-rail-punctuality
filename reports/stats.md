# Statistical tests

Based on 3,240 train-station delays collected so far. Delay is minutes late, with early trains counted as 0. Intervals are 95% bootstrap confidence intervals for the mean.

**Coverage warning:** no snapshots yet in these hours (Irish time): 09:00, 10:00. Until every hour is covered, differences between groups may reflect when the data was sampled, not how the trains run.

## Are DART trains more punctual than other trains?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| DART | 1774 | 20.56 | 14.15 to 27.74 | 57.8% |
| Intercity & Commuter | 1466 | 19.55 | 12.61 to 27.30 | 68.1% |

**Result:** DART trains are later, a small effect (r = -0.19, p = 5.8e-20).

## Is the weekday peak worse than other times?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Peak | 616 | 5.89 | 5.46 to 6.31 | 58.6% |
| Off-peak | 2624 | 23.44 | 17.36 to 29.59 | 63.4% |

**Result:** Off-peak trains are later, a small effect (r = -0.09, p = 0.000219).

## Do weekends differ from weekdays?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Weekend | 1404 | 23.21 | 14.90 to 32.37 | 76.4% |
| Weekday | 1836 | 17.73 | 12.23 to 23.96 | 51.9% |

**Result:** Weekend trains are later, a medium effect (r = 0.30, p = 1.12e-49).
