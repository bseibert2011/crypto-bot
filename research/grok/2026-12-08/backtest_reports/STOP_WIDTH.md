# Stop-width variants of the champion squeeze

Walk-forward out-of-sample (same folds, 1h Alpaca bars, taker fee plus slippage both sides) and the reserved holdout from 2025-12-06. Gate: OOS profit factor >= 1.1 and n >= 50. The holdout is shown, not graded.

Every variant keeps the champion entry and the champion take-profit PRICE; only the stop moves further from the entry. Risk-scaled rows cut the size to 1/k so the dollar risk per trade matches the champion. Win rate and profit factor are identical with or without scaling (every trade is multiplied by the same number), so the two rows differ in average return and drawdown only.

| Variant | Sizing | OOS n | Win rate | Avg %/trade | PF | Hold n | Hold PF | Avg R (per $ risked) | Stop past 12% cap | Gate |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| champion (current stop) | same size | 2330 | 36.0% | 1.16% | 1.42 | 1380 | 1.40 | -0.11 | 4% | PASS |
| stop 1.25x wider | same size | 2265 | 40.0% | 1.24% | 1.43 | 1336 | 1.38 | -0.08 | 11% | PASS |
| stop 1.25x wider | risk-scaled (1/k) | 2265 | 40.0% | 0.99% | 1.43 | 1336 | 1.38 | -0.08 | 11% | PASS |
| stop 1.5x wider | same size | 2218 | 43.4% | 1.31% | 1.43 | 1298 | 1.44 | -0.06 | 14% | PASS |
| stop 1.5x wider | risk-scaled (1/k) | 2218 | 43.4% | 0.87% | 1.43 | 1298 | 1.44 | -0.06 | 14% | PASS |
| stop 2x wider | same size | 2140 | 48.6% | 1.52% | 1.48 | 1265 | 1.48 | -0.03 | 21% | PASS |
| stop 2x wider | risk-scaled (1/k) | 2140 | 48.6% | 0.76% | 1.48 | 1265 | 1.48 | -0.03 | 21% | PASS |

## Is the difference from the champion real? (paired bootstrap by calendar week, 95% interval, variant minus champion, same size)

| Variant | Window | Weeks | PF difference | Avg %/trade difference | Interval includes zero? |
|---|---|---:|---|---|---|
| stop 1.25x wider | oos | 153 | -0.05 to +0.06 | -0.06% to +0.22% | yes (not distinguishable) |
| stop 1.25x wider | holdout | 53 | -0.10 to +0.11 | -0.16% to +0.29% | yes (not distinguishable) |
| stop 1.5x wider | oos | 153 | -0.06 to +0.08 | -0.02% to +0.33% | yes (not distinguishable) |
| stop 1.5x wider | holdout | 53 | -0.06 to +0.18 | -0.04% to +0.52% | yes (not distinguishable) |
| stop 2x wider | oos | 153 | -0.04 to +0.18 | +0.07% to +0.66% | PF: yes, avg: no |
| stop 2x wider | holdout | 53 | -0.08 to +0.29 | -0.03% to +0.80% | yes (not distinguishable) |

Avg %/trade is a fraction of the position size shown in the Sizing column, not of account equity. 'Stop past 12% cap' is the share of OOS trades whose stop sits further than the live bot's 12% hard cap.
