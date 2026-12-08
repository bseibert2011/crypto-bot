# mean_reversion_rsi2_bb__fixed_2_5r  —  FAIL

- Title: RSI(2) + lower Bollinger mean reversion (chop only) + Fixed 2.5R take-profit, 96h time stop
- Version: 1.0+1.0
- Source: lab
- Champion: False
- Notes: Chop mean-reversion with the champion exit.
- Gate: walk-forward OOS profit factor ≥ 1.1 and n ≥ 50.
- Reserved holdout starts 2025-12-06 (reported, not used to pass/fail).
- Costs: Alpaca tier-1 taker (25 bps) plus bucket slippage, both sides. Signal on close, fill next open.

## Verdict

**FAIL** — profit_factor_below_gate pf=0.8245417900336064 < 1.1

## Walk-forward out-of-sample (pooled test folds)

| Metric | Value |
|---|---:|
| Trades | 3865 |
| Win rate | 33.1% |
| Avg return / trade (after costs) | -0.5% |
| Median return | -2.8% |
| Profit factor | 0.82 |
| Expectancy | -0.5% |
| Median hold (hours) | 20.0 |

## Folds

| Train through | Test through | n | Win rate | Avg ret | Profit factor |
|---|---|---:|---:|---:|---:|
| 2022-12-31 | 2023-12-31 | 942 | 35.5% | -0.3% | 0.86 |
| 2023-12-31 | 2024-12-31 | 1454 | 34.2% | -0.1% | 0.95 |
| 2024-12-31 | 2025-12-05 | 1469 | 30.4% | -0.9% | 0.70 |

## Reserved holdout (not used for the gate)

| Metric | Value |
|---|---:|
| Trades | 2331 |
| Win rate | 32.6% |
| Avg return / trade (after costs) | -0.6% |
| Median return | -2.9% |
| Profit factor | 0.75 |
| Expectancy | -0.6% |
| Median hold (hours) | 21.0 |

Unit equity and unit drawdown assume rolling the full book from one trade to the next; they are diagnostics, not what a $500 account with a $250 floor would see.
