# vol_squeeze__partial_1_5r_runner  —  PASS

- Title: Volatility squeeze breakout + Sell 50% at 1.5R, stop to breakeven, runner at 2.5R
- Version: 1.0+1.0
- Source: champion-exit
- Champion: False
- Notes: Same squeeze entry, 1.5R partial + 2.5R runner.
- Gate: walk-forward OOS profit factor ≥ 1.1 and n ≥ 50.
- Reserved holdout starts 2025-12-06 (reported, not used to pass/fail).
- Costs: Alpaca tier-1 taker (25 bps) plus bucket slippage, both sides. Signal on close, fill next open.

## Verdict

**PASS**

## Walk-forward out-of-sample (pooled test folds)

| Metric | Value |
|---|---:|
| Trades | 2413 |
| Win rate | 45.9% |
| Avg return / trade (after costs) | 0.8% |
| Median return | -1.9% |
| Profit factor | 1.36 |
| Expectancy | 0.8% |
| Median hold (hours) | 17.0 |

## Folds

| Train through | Test through | n | Win rate | Avg ret | Profit factor |
|---|---|---:|---:|---:|---:|
| 2022-12-31 | 2023-12-31 | 978 | 53.9% | 2.7% | 2.43 |
| 2023-12-31 | 2024-12-31 | 661 | 37.4% | -0.6% | 0.79 |
| 2024-12-31 | 2025-12-05 | 774 | 43.0% | -0.3% | 0.89 |

## Reserved holdout (not used for the gate)

| Metric | Value |
|---|---:|
| Trades | 1418 |
| Win rate | 46.8% |
| Avg return / trade (after costs) | 0.7% |
| Median return | -2.0% |
| Profit factor | 1.35 |
| Expectancy | 0.7% |
| Median hold (hours) | 18.0 |

Unit equity and unit drawdown assume rolling the full book from one trade to the next; they are diagnostics, not what a $500 account with a $250 floor would see.
