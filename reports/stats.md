# Statistical tests

Based on 8,699 train-station delays collected so far. Delay is minutes late, with early trains counted as 0. Intervals are 95% bootstrap confidence intervals for the mean.

**Coverage:** snapshots cover every hour from 06:00 to 23:59 (Irish time).

## Are DART trains more punctual than other trains?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| DART | 4761 | 13.58 | 10.73 to 16.80 | 60.2% |
| Intercity & Commuter | 3938 | 13.61 | 10.30 to 17.30 | 67.6% |

**Result:** Intercity & Commuter trains are later, a small effect (r = -0.16, p = 3.2e-36).

## Is the weekday peak worse than other times?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Peak | 2825 | 4.92 | 4.74 to 5.09 | 65.0% |
| Off-peak | 5874 | 17.76 | 14.55 to 21.24 | 62.8% |

**Result:** No clear difference (p >= 0.05).

## Do weekends differ from weekdays?

| Group | Trains | Mean delay (min) | 95% CI | On time (within 5 min) |
|---|---|---|---|---|
| Weekend | 1836 | 18.71 | 12.40 to 25.77 | 75.1% |
| Weekday | 6863 | 12.22 | 10.11 to 14.74 | 60.5% |

**Result:** Weekend trains are later, a small effect (r = 0.21, p = 3.16e-42).
