# Wide gate: bigger universe and 15-minute versions

**PRELIMINARY: Coinbase 15m history was still downloading; Coinbase 15m rows cover ~61 of 107 coins (Coinbase 1h and Alpaca rows are complete).**

Written 2026-12-07T21:28:55Z (UTC). Paper research only. Rules: 50+ OOS trades and OOS profit factor >= 1.1; holdout from 2025-12-06 shown, not graded.
Coinbase costs: 0.25% taker + slippage = 2x measured spread (20-80 bps; majors 8 bps) per side. Alpaca costs: live bot model (0.25% taker + bucket slippage) per side.

Verdict PASS* = passes the pooled rule but fewer than 2 of 3 folds have PF >= 1 or the holdout PF is below 1 (the pass is carried by one period, so treat it as not robust).

| Dataset | Strategy | TF | Verdict | Folds PF>=1 | OOS n | /day | WR | avg % | avg R | PF | Hold PF | overlap PF | new-coin PF | 1h Alpaca PF |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| alpaca | `vol_squeeze__fixed_2_5r` | 15m | FAIL | 1/3 | 6641 | 6.2 | 33.59% | 0.01% | -0.55 | 1.01 | 0.98 | — | — | 1.42 |
| alpaca | `vol_squeeze__fixed_2_5r` | 15m_x2 | PASS* | 1/3 | 5232 | 4.9 | 35.70% | 0.80% | -0.21 | 1.33 | 0.96 | — | — | 1.42 |
| alpaca | `vol_squeeze__partial_1_5r_runner` | 15m | FAIL | 1/3 | 6760 | 6.3 | 37.41% | -0.13% | -0.58 | 0.91 | 0.88 | — | — | 1.36 |
| alpaca | `vol_squeeze__partial_1_5r_runner` | 15m_x2 | PASS* | 1/3 | 5411 | 5.1 | 43.91% | 0.60% | -0.20 | 1.28 | 1.07 | — | — | 1.36 |
| alpaca | `vol_squeeze_wide125__fixed_2_5r_tp_kept125` | 15m | FAIL | 1/3 | 6486 | 6.1 | 37.23% | 0.04% | -0.44 | 1.02 | 1.03 | — | — | 1.43 |
| alpaca | `vol_squeeze_wide125__fixed_2_5r_tp_kept125` | 15m_x2 | PASS* | 1/3 | 5063 | 4.7 | 39.64% | 1.00% | -0.15 | 1.40 | 1.00 | — | — | 1.43 |
| alpaca | `vol_squeeze_wide150__fixed_2_5r_tp_kept150` | 15m | FAIL | 1/3 | 6371 | 6.0 | 40.59% | 0.10% | -0.35 | 1.05 | 1.05 | — | — | 1.43 |
| alpaca | `vol_squeeze_wide150__fixed_2_5r_tp_kept150` | 15m_x2 | PASS* | 1/3 | 4946 | 4.6 | 42.52% | 1.11% | -0.11 | 1.44 | 1.05 | — | — | 1.43 |
| alpaca | `vol_squeeze_wide200__fixed_2_5r_tp_kept200` | 15m | FAIL | 1/3 | 6217 | 5.8 | 45.28% | 0.18% | -0.24 | 1.10 | 1.07 | — | — | 1.48 |
| alpaca | `vol_squeeze_wide200__fixed_2_5r_tp_kept200` | 15m_x2 | PASS* | 1/3 | 4754 | 4.4 | 46.87% | 1.40% | -0.05 | 1.56 | 1.08 | — | — | 1.48 |
| alpaca | `hammer_sweep__fixed_2_5r` | 15m | FAIL | 0/3 | 15391 | 14.4 | 30.08% | -0.75% | -0.70 | 0.56 | 0.50 | — | — | 0.87 |
| alpaca | `hammer_sweep__fixed_2_5r` | 15m_x2 | FAIL | 1/3 | 9956 | 9.3 | 34.90% | -0.44% | -0.29 | 0.82 | 0.78 | — | — | 0.87 |
| alpaca | `mean_reversion_rsi2_bb__fixed_2_5r` | 15m | FAIL | 0/3 | 17570 | 16.4 | 30.31% | -0.79% | -0.76 | 0.50 | 0.43 | — | — | 0.82 |
| alpaca | `mean_reversion_rsi2_bb__fixed_2_5r` | 15m_x2 | FAIL | 0/3 | 10300 | 9.6 | 33.87% | -0.63% | -0.33 | 0.72 | 0.70 | — | — | 0.82 |
| alpaca | `trend_pullback__fixed_2_5r` | 15m | FAIL | 0/3 | 1357 | 1.3 | 31.39% | -0.64% | -0.58 | 0.63 | 0.54 | — | — | 0.78 |
| alpaca | `trend_pullback__fixed_2_5r` | 15m_x2 | FAIL | 1/3 | 1278 | 1.2 | 33.65% | -0.49% | -0.28 | 0.81 | 0.64 | — | — | 0.78 |
| alpaca | `vol_squeeze__time_stop` | 15m | FAIL | 0/3 | 7487 | 7.0 | 21.10% | -1.08% | -0.81 | 0.26 | 0.26 | — | — | 0.42 |
| alpaca | `vol_squeeze__time_stop` | 15m_x2 | FAIL | 0/3 | 6576 | 6.1 | 28.86% | -1.18% | -0.43 | 0.35 | 0.33 | — | — | 0.42 |
| alpaca | `vol_squeeze__trail_atr` | 15m | FAIL | 0/3 | 6781 | 6.3 | 17.56% | -1.08% | -0.82 | 0.26 | 0.29 | — | — | 0.43 |
| alpaca | `vol_squeeze__trail_atr` | 15m_x2 | FAIL | 0/3 | 5576 | 5.2 | 20.82% | -1.33% | -0.46 | 0.36 | 0.40 | — | — | 0.43 |
| alpaca | `vol_squeeze_fundneutral__fixed_2_5r` | 15m | FAIL | 0/3 | 1531 | 1.4 | 31.55% | -0.55% | -0.71 | 0.64 | 1.05 | — | — | — |
| alpaca | `vol_squeeze_fundneutral__fixed_2_5r` | 15m_x2 | FAIL | 0/3 | 1295 | 1.2 | 33.51% | -0.82% | -0.37 | 0.65 | 1.12 | — | — | — |
| alpaca | `vol_squeeze_fundskip__fixed_2_5r` | 15m | FAIL | 0/3 | 2893 | 2.7 | 31.01% | -0.45% | -0.70 | 0.72 | 1.03 | — | — | — |
| alpaca | `vol_squeeze_fundskip__fixed_2_5r` | 15m_x2 | FAIL | 0/3 | 2371 | 2.2 | 32.48% | -0.61% | -0.37 | 0.75 | 1.08 | — | — | — |
| alpaca | `volume_breakout__fixed_2_5r` | 15m | FAIL | 0/3 | 9883 | 9.2 | 29.91% | -0.83% | -0.69 | 0.51 | 0.46 | — | — | 0.66 |
| alpaca | `volume_breakout__fixed_2_5r` | 15m_x2 | FAIL | 1/3 | 6701 | 6.3 | 34.20% | -0.68% | -0.27 | 0.72 | 0.68 | — | — | 0.66 |
| coinbase | `vol_squeeze__fixed_2_5r` | 15m | FAIL | 0/3 | 10267 | 9.6 | 27.47% | -0.95% | -0.79 | 0.45 | 0.42 | 0.41 | 0.48 | 1.42 |
| coinbase | `vol_squeeze__fixed_2_5r` | 15m_x2 | FAIL | 0/3 | 8560 | 8.0 | 30.32% | -1.03% | -0.42 | 0.60 | 0.58 | 0.56 | 0.64 | 1.42 |
| coinbase | `vol_squeeze__fixed_2_5r` | 1h | FAIL | 0/3 | 4812 | 4.5 | 28.57% | -1.05% | -0.39 | 0.64 | 0.53 | 0.64 | 0.65 | 1.42 |
| coinbase | `vol_squeeze__partial_1_5r_runner` | 15m | FAIL | 0/3 | 10374 | 9.7 | 31.42% | -0.97% | -0.80 | 0.36 | 0.34 | 0.33 | 0.40 | 1.36 |
| coinbase | `vol_squeeze__partial_1_5r_runner` | 15m_x2 | FAIL | 0/3 | 8670 | 8.1 | 37.17% | -1.02% | -0.41 | 0.57 | 0.54 | 0.53 | 0.61 | 1.36 |
| coinbase | `vol_squeeze__partial_1_5r_runner` | 1h | FAIL | 0/3 | 4863 | 4.5 | 38.31% | -1.03% | -0.38 | 0.60 | 0.52 | 0.60 | 0.60 | 1.36 |
| coinbase | `vol_squeeze_wide125__fixed_2_5r_tp_kept125` | 15m | FAIL | 0/3 | 10025 | 9.4 | 31.20% | -0.98% | -0.65 | 0.47 | 0.44 | 0.44 | 0.50 | 1.43 |
| coinbase | `vol_squeeze_wide125__fixed_2_5r_tp_kept125` | 15m_x2 | FAIL | 0/3 | 8255 | 7.7 | 34.29% | -1.02% | -0.34 | 0.63 | 0.61 | 0.59 | 0.67 | 1.43 |
| coinbase | `vol_squeeze_wide125__fixed_2_5r_tp_kept125` | 1h | FAIL | 0/3 | 4680 | 4.4 | 32.63% | -1.09% | -0.32 | 0.66 | 0.55 | 0.64 | 0.68 | 1.43 |
| coinbase | `vol_squeeze_wide150__fixed_2_5r_tp_kept150` | 15m | FAIL | 0/3 | 9847 | 9.2 | 34.58% | -0.98% | -0.54 | 0.49 | 0.45 | 0.46 | 0.53 | 1.43 |
| coinbase | `vol_squeeze_wide150__fixed_2_5r_tp_kept150` | 15m_x2 | FAIL | 0/3 | 8025 | 7.5 | 37.33% | -0.99% | -0.28 | 0.65 | 0.61 | 0.61 | 0.69 | 1.43 |
| coinbase | `vol_squeeze_wide150__fixed_2_5r_tp_kept150` | 1h | FAIL | 0/3 | 4588 | 4.3 | 36.03% | -1.12% | -0.28 | 0.68 | 0.53 | 0.66 | 0.69 | 1.43 |
| coinbase | `vol_squeeze_wide200__fixed_2_5r_tp_kept200` | 15m | FAIL | 0/3 | 9614 | 9.0 | 39.04% | -1.00% | -0.41 | 0.51 | 0.48 | 0.48 | 0.54 | 1.48 |
| coinbase | `vol_squeeze_wide200__fixed_2_5r_tp_kept200` | 15m_x2 | FAIL | 0/3 | 7725 | 7.2 | 40.65% | -0.97% | -0.21 | 0.67 | 0.60 | 0.64 | 0.70 | 1.48 |
| coinbase | `vol_squeeze_wide200__fixed_2_5r_tp_kept200` | 1h | FAIL | 0/3 | 4427 | 4.1 | 41.45% | -1.08% | -0.21 | 0.71 | 0.54 | 0.71 | 0.71 | 1.48 |
| coinbase | `hammer_sweep__fixed_2_5r` | 15m | FAIL | 0/3 | 31944 | 29.9 | 27.85% | -0.98% | -0.73 | 0.46 | 0.44 | 0.45 | 0.47 | 0.87 |
| coinbase | `hammer_sweep__fixed_2_5r` | 15m_x2 | FAIL | 0/3 | 19994 | 18.7 | 32.23% | -0.98% | -0.37 | 0.63 | 0.59 | 0.62 | 0.65 | 0.87 |
| coinbase | `hammer_sweep__fixed_2_5r` | 1h | FAIL | 0/3 | 12308 | 11.5 | 29.78% | -1.02% | -0.34 | 0.68 | 0.58 | 0.66 | 0.69 | 0.87 |
| coinbase | `mean_reversion_rsi2_bb__fixed_2_5r` | 15m | FAIL | 0/3 | 38298 | 35.8 | 28.78% | -0.91% | -0.72 | 0.48 | 0.42 | 0.46 | 0.50 | 0.82 |
| coinbase | `mean_reversion_rsi2_bb__fixed_2_5r` | 15m_x2 | FAIL | 0/3 | 21570 | 20.2 | 32.26% | -0.85% | -0.36 | 0.67 | 0.57 | 0.63 | 0.69 | 0.82 |
| coinbase | `mean_reversion_rsi2_bb__fixed_2_5r` | 1h | FAIL | 0/3 | 13203 | 12.3 | 30.27% | -0.86% | -0.33 | 0.72 | 0.56 | 0.76 | 0.70 | 0.82 |
| coinbase | `trend_pullback__fixed_2_5r` | 15m | FAIL | 0/3 | 2503 | 2.3 | 31.40% | -0.79% | -0.56 | 0.56 | 0.43 | 0.53 | 0.59 | 0.78 |
| coinbase | `trend_pullback__fixed_2_5r` | 15m_x2 | FAIL | 1/3 | 2347 | 2.2 | 34.43% | -0.63% | -0.25 | 0.76 | 0.56 | 0.75 | 0.76 | 0.78 |
| coinbase | `trend_pullback__fixed_2_5r` | 1h | FAIL | 1/3 | 802 | 0.7 | 32.42% | -0.66% | -0.21 | 0.81 | 0.65 | 0.73 | 0.84 | 0.78 |
| coinbase | `vol_squeeze__time_stop` | 15m | FAIL | 0/3 | 11052 | 10.3 | 23.18% | -0.96% | -0.80 | 0.33 | 0.35 | 0.30 | 0.36 | 0.42 |
| coinbase | `vol_squeeze__time_stop` | 15m_x2 | FAIL | 0/3 | 10150 | 9.5 | 30.66% | -0.95% | -0.39 | 0.47 | 0.46 | 0.45 | 0.49 | 0.42 |
| coinbase | `vol_squeeze__time_stop` | 1h | FAIL | 0/3 | 5267 | 4.9 | 29.92% | -0.97% | -0.37 | 0.59 | 0.56 | 0.58 | 0.59 | 0.42 |
| coinbase | `vol_squeeze__trail_atr` | 15m | FAIL | 0/3 | 10690 | 10.0 | 17.79% | -0.97% | -0.81 | 0.31 | 0.36 | 0.29 | 0.34 | 0.43 |
| coinbase | `vol_squeeze__trail_atr` | 15m_x2 | FAIL | 0/3 | 9168 | 8.6 | 21.97% | -1.00% | -0.42 | 0.50 | 0.55 | 0.45 | 0.56 | 0.43 |
| coinbase | `vol_squeeze__trail_atr` | 1h | FAIL | 0/3 | 5059 | 4.7 | 24.23% | -0.95% | -0.36 | 0.57 | 0.52 | 0.56 | 0.58 | 0.43 |
| coinbase | `vol_squeeze_fundneutral__fixed_2_5r` | 15m | FAIL | 0/3 | 1599 | 1.5 | 28.58% | -0.88% | -0.80 | 0.44 | 0.33 | 0.44 | — | — |
| coinbase | `vol_squeeze_fundneutral__fixed_2_5r` | 15m_x2 | FAIL | 0/3 | 1395 | 1.3 | 31.83% | -1.01% | -0.42 | 0.56 | 0.47 | 0.56 | — | — |
| coinbase | `vol_squeeze_fundneutral__fixed_2_5r` | 1h | FAIL | 0/3 | 471 | 0.4 | 28.45% | -1.04% | -0.45 | 0.58 | 0.55 | 0.58 | — | — |
| coinbase | `vol_squeeze_fundskip__fixed_2_5r` | 15m | FAIL | 0/3 | 3238 | 3.0 | 27.73% | -0.90% | -0.82 | 0.43 | 0.35 | 0.43 | — | — |
| coinbase | `vol_squeeze_fundskip__fixed_2_5r` | 15m_x2 | FAIL | 0/3 | 2719 | 2.5 | 30.12% | -1.04% | -0.45 | 0.56 | 0.48 | 0.56 | — | — |
| coinbase | `vol_squeeze_fundskip__fixed_2_5r` | 1h | FAIL | 0/3 | 999 | 0.9 | 27.03% | -1.18% | -0.46 | 0.54 | 0.53 | 0.54 | — | — |
| coinbase | `volume_breakout__fixed_2_5r` | 15m | FAIL | 0/3 | 37614 | 35.2 | 29.43% | -0.87% | -0.66 | 0.52 | 0.46 | 0.48 | 0.55 | 0.66 |
| coinbase | `volume_breakout__fixed_2_5r` | 15m_x2 | FAIL | 0/3 | 21068 | 19.7 | 33.37% | -0.76% | -0.30 | 0.71 | 0.62 | 0.67 | 0.74 | 0.66 |
| coinbase | `volume_breakout__fixed_2_5r` | 1h | FAIL | 0/3 | 14570 | 13.6 | 31.50% | -0.78% | -0.25 | 0.76 | 0.65 | 0.73 | 0.77 | 0.66 |
