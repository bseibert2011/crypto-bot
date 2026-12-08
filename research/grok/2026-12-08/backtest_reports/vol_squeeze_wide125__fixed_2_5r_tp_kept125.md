# vol_squeeze_wide125__fixed_2_5r_tp_kept125  —  PASS

- Title: Squeeze, stop 1.25x wider (size /1.25) + Champion take-profit price kept, 96h time stop
- Version: 1.0+1.0
- Source: stop-width
- Champion: False
- Notes: Champion squeeze entry with the stop 1.25x further from entry, the take-profit price unchanged, and size cut to 1/1.25 so dollar risk per trade is unchanged. Answers 'does the stop need more room?'.
- Gate: walk-forward OOS profit factor ≥ 1.1 and n ≥ 50.
- Reserved holdout starts 2025-12-06 (reported, not used to pass/fail).
- Costs: Alpaca tier-1 taker (25 bps) plus bucket slippage, both sides. Signal on close, fill next open.

## Verdict

**PASS**

## Walk-forward out-of-sample (pooled test folds)

| Metric | Value |
|---|---:|
| Trades | 2265 |
| Win rate | 40.0% |
| Avg return / trade (after costs) | 1.2% |
| Median return | -2.6% |
| Profit factor | 1.43 |
| Expectancy | 1.2% |
| Median hold (hours) | 24.0 |

## Folds

| Train through | Test through | n | Win rate | Avg ret | Profit factor |
|---|---|---:|---:|---:|---:|
| 2022-12-31 | 2023-12-31 | 886 | 48.6% | 3.8% | 2.65 |
| 2023-12-31 | 2024-12-31 | 630 | 31.7% | -0.7% | 0.81 |
| 2024-12-31 | 2025-12-05 | 749 | 36.8% | -0.2% | 0.92 |

## Reserved holdout (not used for the gate)

| Metric | Value |
|---|---:|
| Trades | 1336 |
| Win rate | 41.2% |
| Avg return / trade (after costs) | 1.0% |
| Median return | -2.7% |
| Profit factor | 1.38 |
| Expectancy | 1.0% |
| Median hold (hours) | 26.0 |

Unit equity and unit drawdown assume rolling the full book from one trade to the next; they are diagnostics, not what a $500 account with a $250 floor would see.
