# vol_squeeze_wide200__fixed_2_5r_tp_kept200  —  PASS

- Title: Squeeze, stop 2x wider (size /2) + Champion take-profit price kept, 96h time stop
- Version: 1.0+1.0
- Source: stop-width
- Champion: False
- Notes: Champion squeeze entry with the stop 2x further from entry, the take-profit price unchanged, and size cut to 1/2 so dollar risk per trade is unchanged. Answers 'does the stop need more room?'.
- Gate: walk-forward OOS profit factor ≥ 1.1 and n ≥ 50.
- Reserved holdout starts 2025-12-06 (reported, not used to pass/fail).
- Costs: Alpaca tier-1 taker (25 bps) plus bucket slippage, both sides. Signal on close, fill next open.

## Verdict

**PASS**

## Walk-forward out-of-sample (pooled test folds)

| Metric | Value |
|---|---:|
| Trades | 2140 |
| Win rate | 48.6% |
| Avg return / trade (after costs) | 1.5% |
| Median return | -0.6% |
| Profit factor | 1.48 |
| Expectancy | 1.5% |
| Median hold (hours) | 39.5 |

## Folds

| Train through | Test through | n | Win rate | Avg ret | Profit factor |
|---|---|---:|---:|---:|---:|
| 2022-12-31 | 2023-12-31 | 832 | 56.2% | 4.2% | 2.66 |
| 2023-12-31 | 2024-12-31 | 598 | 42.3% | -0.2% | 0.93 |
| 2024-12-31 | 2025-12-05 | 710 | 44.9% | -0.2% | 0.96 |

## Reserved holdout (not used for the gate)

| Metric | Value |
|---|---:|
| Trades | 1265 |
| Win rate | 50.1% |
| Avg return / trade (after costs) | 1.4% |
| Median return | 0.0% |
| Profit factor | 1.48 |
| Expectancy | 1.4% |
| Median hold (hours) | 41.0 |

Unit equity and unit drawdown assume rolling the full book from one trade to the next; they are diagnostics, not what a $500 account with a $250 floor would see.
