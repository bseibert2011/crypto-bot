# vol_squeeze__time_stop  —  FAIL

- Title: Volatility squeeze breakout + 24h time stop with hard stop, no fixed take-profit
- Version: 1.0+1.0
- Source: champion-exit
- Champion: False
- Notes: Same squeeze entry, 24h time stop, no fixed TP.
- Gate: walk-forward OOS profit factor ≥ 1.1 and n ≥ 50.
- Reserved holdout starts 2025-12-06 (reported, not used to pass/fail).
- Costs: Alpaca tier-1 taker (25 bps) plus bucket slippage, both sides. Signal on close, fill next open.

## Verdict

**FAIL** — profit_factor_below_gate pf=0.42186341729555865 < 1.1

## Walk-forward out-of-sample (pooled test folds)

| Metric | Value |
|---|---:|
| Trades | 2589 |
| Win rate | 28.2% |
| Avg return / trade (after costs) | -1.4% |
| Median return | -2.1% |
| Profit factor | 0.42 |
| Expectancy | -1.4% |
| Median hold (hours) | 24.0 |

## Folds

| Train through | Test through | n | Win rate | Avg ret | Profit factor |
|---|---|---:|---:|---:|---:|
| 2022-12-31 | 2023-12-31 | 1032 | 26.4% | -1.4% | 0.39 |
| 2023-12-31 | 2024-12-31 | 710 | 26.9% | -1.5% | 0.42 |
| 2024-12-31 | 2025-12-05 | 847 | 31.4% | -1.3% | 0.47 |

## Reserved holdout (not used for the gate)

| Metric | Value |
|---|---:|
| Trades | 1521 |
| Win rate | 28.5% |
| Avg return / trade (after costs) | -1.0% |
| Median return | -2.0% |
| Profit factor | 0.51 |
| Expectancy | -1.0% |
| Median hold (hours) | 24.0 |

Unit equity and unit drawdown assume rolling the full book from one trade to the next; they are diagnostics, not what a $500 account with a $250 floor would see.
