# volume_breakout__fixed_2_5r  —  FAIL

- Title: Donchian breakout with volume confirmation + Fixed 2.5R take-profit, 96h time stop
- Version: 1.0+1.0
- Source: lab
- Champion: False
- Notes: Volume-confirmed breakout with the champion exit.
- Gate: walk-forward OOS profit factor ≥ 1.1 and n ≥ 50.
- Reserved holdout starts 2025-12-06 (reported, not used to pass/fail).
- Costs: Alpaca tier-1 taker (25 bps) plus bucket slippage, both sides. Signal on close, fill next open.

## Verdict

**FAIL** — profit_factor_below_gate pf=0.6618610736481326 < 1.1

## Walk-forward out-of-sample (pooled test folds)

| Metric | Value |
|---|---:|
| Trades | 3083 |
| Win rate | 30.5% |
| Avg return / trade (after costs) | -1.0% |
| Median return | -3.0% |
| Profit factor | 0.66 |
| Expectancy | -1.0% |
| Median hold (hours) | 17.0 |

## Folds

| Train through | Test through | n | Win rate | Avg ret | Profit factor |
|---|---|---:|---:|---:|---:|
| 2022-12-31 | 2023-12-31 | 901 | 31.5% | -0.8% | 0.70 |
| 2023-12-31 | 2024-12-31 | 1047 | 32.0% | -0.9% | 0.71 |
| 2024-12-31 | 2025-12-05 | 1135 | 28.2% | -1.2% | 0.59 |

## Reserved holdout (not used for the gate)

| Metric | Value |
|---|---:|
| Trades | 1486 |
| Win rate | 29.0% |
| Avg return / trade (after costs) | -1.0% |
| Median return | -3.2% |
| Profit factor | 0.64 |
| Expectancy | -1.0% |
| Median hold (hours) | 15.0 |

Unit equity and unit drawdown assume rolling the full book from one trade to the next; they are diagnostics, not what a $500 account with a $250 floor would see.
