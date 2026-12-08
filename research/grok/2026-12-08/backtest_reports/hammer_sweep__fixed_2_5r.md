# hammer_sweep__fixed_2_5r  —  FAIL

- Title: Hammer after a prior-low sweep (TikTok batch 2 formalization) + Fixed 2.5R take-profit, 96h time stop
- Version: 1.0+1.0
- Source: tiktok-batch2
- Champion: False
- Notes: ChartTactix / TradrQuant hammer-after-sweep idea, mechanical formalization. Reviews recommended skip as a live rule; included so the gate can score it.
- Gate: walk-forward OOS profit factor ≥ 1.1 and n ≥ 50.
- Reserved holdout starts 2025-12-06 (reported, not used to pass/fail).
- Costs: Alpaca tier-1 taker (25 bps) plus bucket slippage, both sides. Signal on close, fill next open.

## Verdict

**FAIL** — profit_factor_below_gate pf=0.8729679414634578 < 1.1

## Walk-forward out-of-sample (pooled test folds)

| Metric | Value |
|---|---:|
| Trades | 3897 |
| Win rate | 32.1% |
| Avg return / trade (after costs) | -0.4% |
| Median return | -3.1% |
| Profit factor | 0.87 |
| Expectancy | -0.4% |
| Median hold (hours) | 22.0 |

## Folds

| Train through | Test through | n | Win rate | Avg ret | Profit factor |
|---|---|---:|---:|---:|---:|
| 2022-12-31 | 2023-12-31 | 1029 | 37.0% | 0.9% | 1.33 |
| 2023-12-31 | 2024-12-31 | 1554 | 28.6% | -1.0% | 0.67 |
| 2024-12-31 | 2025-12-05 | 1314 | 32.5% | -0.6% | 0.81 |

## Reserved holdout (not used for the gate)

| Metric | Value |
|---|---:|
| Trades | 2214 |
| Win rate | 32.3% |
| Avg return / trade (after costs) | -0.4% |
| Median return | -2.9% |
| Profit factor | 0.86 |
| Expectancy | -0.4% |
| Median hold (hours) | 21.0 |

Unit equity and unit drawdown assume rolling the full book from one trade to the next; they are diagnostics, not what a $500 account with a $250 floor would see.
