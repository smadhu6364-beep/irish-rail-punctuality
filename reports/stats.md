# Statistical tests

Based on 6,267 train-station delays collected so far. Delay is minutes late, with early trains counted as 0. Intervals are 95% bootstrap confidence intervals for the mean.

**Coverage:** snapshots cover every hour from 06:00 to 23:59 (Irish time).

## Are DART trains more punctual than other trains?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| DART | 3419 | 13.60 | 10.44 to 17.39 | 58.4% |
| Intercity & Commuter | 2848 | 12.58 | 9.01 to 16.64 | 67.2% |

**Result:** DART trains are later, a small effect (r = -0.18, p = 8.52e-34).

## Is the weekday peak worse than other times?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Peak | 1850 | 4.89 | 4.68 to 5.12 | 65.6% |
| Off-peak | 4417 | 16.59 | 13.06 to 20.45 | 61.1% |

**Result:** Off-peak trains are later, a small effect (r = 0.03, p = 0.0348).

## Do weekends differ from weekdays?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Weekend | 1404 | 23.21 | 14.90 to 32.46 | 76.4% |
| Weekday | 4863 | 10.23 | 8.14 to 12.55 | 58.4% |

**Result:** Weekend trains are later, a small effect (r = 0.24, p = 7.23e-44).
