# vol_squeeze__trail_atr  —  FAIL

- Title: Volatility squeeze breakout + Trailing ATR stop (never loosened), 96h time stop
- Version: 1.0+1.0
- Source: champion-exit
- Champion: False
- Notes: Same squeeze entry, trailing ATR exit.
- Gate: walk-forward OOS profit factor ≥ 1.1 and n ≥ 50.
- Reserved holdout starts 2025-12-06 (reported, not used to pass/fail).
- Costs: Alpaca tier-1 taker (25 bps) plus bucket slippage, both sides. Signal on close, fill next open.

## Verdict

**FAIL** — profit_factor_below_gate pf=0.43467107277728295 < 1.1

## Walk-forward out-of-sample (pooled test folds)

| Metric | Value |
|---|---:|
| Trades | 2309 |
| Win rate | 23.8% |
| Avg return / trade (after costs) | -1.3% |
| Median return | -2.0% |
| Profit factor | 0.43 |
| Expectancy | -1.3% |
| Median hold (hours) | 17.0 |

## Folds

| Train through | Test through | n | Win rate | Avg ret | Profit factor |
|---|---|---:|---:|---:|---:|
| 2022-12-31 | 2023-12-31 | 865 | 23.1% | -1.3% | 0.41 |
| 2023-12-31 | 2024-12-31 | 669 | 22.1% | -1.5% | 0.39 |
| 2024-12-31 | 2025-12-05 | 775 | 26.1% | -1.1% | 0.50 |

## Reserved holdout (not used for the gate)

| Metric | Value |
|---|---:|
| Trades | 1386 |
| Win rate | 23.4% |
| Avg return / trade (after costs) | -1.1% |
| Median return | -2.0% |
| Profit factor | 0.50 |
| Expectancy | -1.1% |
| Median hold (hours) | 18.0 |

Unit equity and unit drawdown assume rolling the full book from one trade to the next; they are diagnostics, not what a $500 account with a $250 floor would see.
