# trend_pullback__fixed_2_5r  —  FAIL

- Title: EMA trend pullback (RSI cross from oversold) + Fixed 2.5R take-profit, 96h time stop
- Version: 1.0+1.0
- Source: lab
- Champion: False
- Notes: Trend pullback with the champion exit.
- Gate: walk-forward OOS profit factor ≥ 1.1 and n ≥ 50.
- Reserved holdout starts 2025-12-06 (reported, not used to pass/fail).
- Costs: Alpaca tier-1 taker (25 bps) plus bucket slippage, both sides. Signal on close, fill next open.

## Verdict

**FAIL** — profit_factor_below_gate pf=0.7787678735387145 < 1.1

## Walk-forward out-of-sample (pooled test folds)

| Metric | Value |
|---|---:|
| Trades | 290 |
| Win rate | 32.4% |
| Avg return / trade (after costs) | -0.7% |
| Median return | -3.1% |
| Profit factor | 0.78 |
| Expectancy | -0.7% |
| Median hold (hours) | 22.0 |

## Folds

| Train through | Test through | n | Win rate | Avg ret | Profit factor |
|---|---|---:|---:|---:|---:|
| 2022-12-31 | 2023-12-31 | 79 | 35.4% | -0.5% | 0.82 |
| 2023-12-31 | 2024-12-31 | 106 | 34.9% | -0.4% | 0.86 |
| 2024-12-31 | 2025-12-05 | 105 | 27.6% | -1.1% | 0.67 |

## Reserved holdout (not used for the gate)

| Metric | Value |
|---|---:|
| Trades | 120 |
| Win rate | 31.7% |
| Avg return / trade (after costs) | -0.9% |
| Median return | -3.2% |
| Profit factor | 0.68 |
| Expectancy | -0.9% |
| Median hold (hours) | 28.0 |

Unit equity and unit drawdown assume rolling the full book from one trade to the next; they are diagnostics, not what a $500 account with a $250 floor would see.
