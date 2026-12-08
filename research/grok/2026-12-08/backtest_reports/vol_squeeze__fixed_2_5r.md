# vol_squeeze__fixed_2_5r  —  PASS

- Title: Volatility squeeze breakout + Fixed 2.5R take-profit, 96h time stop
- Version: 1.0+1.0
- Source: champion
- Champion: True
- Notes: Live paper bot's current entry and exit. Shadow only; does not change live orders.
- Gate: walk-forward OOS profit factor ≥ 1.1 and n ≥ 50.
- Reserved holdout starts 2025-12-06 (reported, not used to pass/fail).
- Costs: Alpaca tier-1 taker (25 bps) plus bucket slippage, both sides. Signal on close, fill next open.

## Verdict

**PASS**

## Walk-forward out-of-sample (pooled test folds)

| Metric | Value |
|---|---:|
| Trades | 2330 |
| Win rate | 36.0% |
| Avg return / trade (after costs) | 1.2% |
| Median return | -2.6% |
| Profit factor | 1.42 |
| Expectancy | 1.2% |
| Median hold (hours) | 19.0 |

## Folds

| Train through | Test through | n | Win rate | Avg ret | Profit factor |
|---|---|---:|---:|---:|---:|
| 2022-12-31 | 2023-12-31 | 921 | 44.4% | 3.6% | 2.60 |
| 2023-12-31 | 2024-12-31 | 649 | 27.6% | -0.7% | 0.79 |
| 2024-12-31 | 2025-12-05 | 760 | 33.0% | -0.3% | 0.91 |

## Reserved holdout (not used for the gate)

| Metric | Value |
|---|---:|
| Trades | 1380 |
| Win rate | 37.2% |
| Avg return / trade (after costs) | 1.0% |
| Median return | -2.6% |
| Profit factor | 1.40 |
| Expectancy | 1.0% |
| Median hold (hours) | 20.0 |

Unit equity and unit drawdown assume rolling the full book from one trade to the next; they are diagnostics, not what a $500 account with a $250 floor would see.
