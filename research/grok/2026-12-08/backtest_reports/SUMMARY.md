# Strategy Lab gate summary

Walk-forward out-of-sample on 1h Alpaca crypto USD bars. Taker fee plus slippage both sides.
A strategy passes if pooled OOS profit factor >= 1.1 and n >= 50. The reserved holdout is shown but does not decide the gate.

Zero-volume 1h spikes in the Alpaca archive (for example a 1000x PEPE wick on 2025-12-13 and a 60x BONK wick on 2026-05-11) were clipped before the test. That is a data-quality fix, not a parameter search.

| Strategy | Verdict | OOS n | OOS WR | OOS avg | OOS PF | Hold n | Hold PF |
|---|---|---:|---:|---:|---:|---:|---:|
| `vol_squeeze__fixed_2_5r` | PASS | 2330 | 36.0% | 1.2% | 1.42 | 1380 | 1.40 |
| `vol_squeeze__trail_atr` | FAIL | 2309 | 23.8% | -1.3% | 0.43 | 1386 | 0.50 |
| `vol_squeeze__partial_1_5r_runner` | PASS | 2413 | 45.9% | 0.8% | 1.36 | 1418 | 1.35 |
| `vol_squeeze__time_stop` | FAIL | 2589 | 28.2% | -1.4% | 0.42 | 1521 | 0.51 |
| `trend_pullback__fixed_2_5r` | FAIL | 290 | 32.4% | -0.7% | 0.78 | 120 | 0.68 |
| `mean_reversion_rsi2_bb__fixed_2_5r` | FAIL | 3865 | 33.1% | -0.5% | 0.82 | 2331 | 0.75 |
| `volume_breakout__fixed_2_5r` | FAIL | 3083 | 30.5% | -1.0% | 0.66 | 1486 | 0.64 |
| `hammer_sweep__fixed_2_5r` | FAIL | 3897 | 32.1% | -0.4% | 0.87 | 2214 | 0.86 |
| `vol_squeeze_wide125__fixed_2_5r_tp_kept125` | PASS | 2265 | 40.0% | 1.2% | 1.43 | 1336 | 1.38 |
| `vol_squeeze_wide150__fixed_2_5r_tp_kept150` | PASS | 2218 | 43.4% | 1.3% | 1.43 | 1298 | 1.44 |
| `vol_squeeze_wide200__fixed_2_5r_tp_kept200` | PASS | 2140 | 48.6% | 1.5% | 1.48 | 1265 | 1.48 |
| `vol_squeeze_fundskip__fixed_2_5r` | FAIL | 1040 | 28.9% | -0.8% | 0.73 | 629 | 1.76 |
| `vol_squeeze_fundneutral__fixed_2_5r` | FAIL | 518 | 29.3% | -0.8% | 0.71 | 479 | 1.86 |
| `vol_squeeze_oirise__fixed_2_5r` | FAIL | 0 | — | — | — | 0 | — |
