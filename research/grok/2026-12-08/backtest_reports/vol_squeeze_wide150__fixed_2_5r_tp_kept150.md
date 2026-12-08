# vol_squeeze_wide150__fixed_2_5r_tp_kept150  —  PASS

- Title: Squeeze, stop 1.5x wider (size /1.5) + Champion take-profit price kept, 96h time stop
- Version: 1.0+1.0
- Source: stop-width
- Champion: False
- Notes: Champion squeeze entry with the stop 1.5x further from entry, the take-profit price unchanged, and size cut to 1/1.5 so dollar risk per trade is unchanged. Answers 'does the stop need more room?'.
- Gate: walk-forward OOS profit factor ≥ 1.1 and n ≥ 50.
- Reserved holdout starts 2025-12-06 (reported, not used to pass/fail).
- Costs: Alpaca tier-1 taker (25 bps) plus bucket slippage, both sides. Signal on close, fill next open.

## Verdict

**PASS**

## Walk-forward out-of-sample (pooled test folds)

| Metric | Value |
|---|---:|
| Trades | 2218 |
| Win rate | 43.4% |
| Avg return / trade (after costs) | 1.3% |
| Median return | -2.4% |
| Profit factor | 1.43 |
| Expectancy | 1.3% |
| Median hold (hours) | 28.0 |

## Folds

| Train through | Test through | n | Win rate | Avg ret | Profit factor |
|---|---|---:|---:|---:|---:|
| 2022-12-31 | 2023-12-31 | 861 | 51.7% | 4.0% | 2.64 |
| 2023-12-31 | 2024-12-31 | 617 | 35.0% | -0.6% | 0.82 |
| 2024-12-31 | 2025-12-05 | 740 | 40.8% | -0.2% | 0.94 |

## Reserved holdout (not used for the gate)

| Metric | Value |
|---|---:|
| Trades | 1298 |
| Win rate | 45.1% |
| Avg return / trade (after costs) | 1.2% |
| Median return | -2.0% |
| Profit factor | 1.44 |
| Expectancy | 1.2% |
| Median hold (hours) | 31.0 |

Unit equity and unit drawdown assume rolling the full book from one trade to the next; they are diagnostics, not what a $500 account with a $250 floor would see.
