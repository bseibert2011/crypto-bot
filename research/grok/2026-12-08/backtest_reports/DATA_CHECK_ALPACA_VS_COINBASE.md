# Data check: champion on Alpaca vs Coinbase 1h history (Dec 7, 2026)

Box-only diagnostic (`scripts/diag_alpaca_vs_coinbase_pf.py`, `scripts/diag_alpaca_tp_wicks.py`).
Same strategy (`vol_squeeze__fixed_2_5r`, 1h), same walk-forward folds, **same Alpaca fee+slippage per coin**, only the bar source differs, on the 24 coins both venues list.

| Bars | OOS trades | Win rate | PF |
|---|---:|---:|---:|
| Alpaca 1h | 1,692 | 33.6% | 1.20 |
| Coinbase 1h | 1,937 | 29.4% | 0.64 |

- Median bar range is the same on both venues (ratio ~1.0), but Alpaca's 99th-percentile bar range is 1.1x–2.8x Coinbase's: Alpaca's history has extra wicks.
- Biggest gaps are the coins with the most wicks: UNI PF 4.71 (Alpaca) vs 0.76 (Coinbase), BCH 2.32 vs 0.77, GRT 1.51 vs 0.78, LINK 1.33 vs 0.55.
- Of 778 Alpaca-backtest take-profit wins with Coinbase bars available, **287 (37%) never reached the TP price on Coinbase** in the same window (0.5% tolerance). Those trades carry about 60% of the TP profit (44.1 of 73.4 unit returns).

Reading: a large part of the champion's 1h Alpaca backtest edge comes from price spikes that appear on Alpaca's thin crypto venue but not on the much bigger Coinbase market. Whether such a spike would really fill the bot's take-profit on Alpaca is unknown (the live bot does trade on Alpaca), so this does not prove the edge is fake, but it means the backtest PF 1.42 should not be trusted at face value. The live Alpaca paper results and the tape's Alpaca-vs-Coinbase split are the real test.
