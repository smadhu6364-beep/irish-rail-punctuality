# Statistical tests

Based on 14,248 train-station delays collected so far. Delay is minutes late, with early trains counted as 0. Intervals are 95% bootstrap confidence intervals for the mean.

**Coverage:** snapshots cover every hour from 06:00 to 23:59 (Irish time).

## Are DART trains more punctual than other trains?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| DART | 7855 | 11.66 | 9.66 to 13.85 | 66.0% |
| Intercity & Commuter | 6393 | 13.64 | 10.98 to 16.55 | 68.6% |

**Result:** Intercity & Commuter trains are later, a small effect (r = -0.10, p = 3.1e-26).

## Is the weekday peak worse than other times?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Peak | 4344 | 5.10 | 4.91 to 5.28 | 64.9% |
| Off-peak | 9904 | 15.81 | 13.44 to 18.39 | 68.2% |

**Result:** Off-peak trains are later, a small effect (r = -0.07, p = 4.27e-10).

## Do weekends differ from weekdays?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Weekend | 3418 | 15.49 | 11.27 to 20.11 | 78.6% |
| Weekday | 10830 | 11.62 | 9.89 to 13.52 | 63.6% |

**Result:** Weekend trains are later, a small effect (r = 0.23, p = 3.49e-89).
