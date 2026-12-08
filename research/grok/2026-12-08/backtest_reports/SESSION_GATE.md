# Time-of-day (ET session) gate — 2026-12-08T03:53:13Z

Coinbase trade-built bars only, lab costs (0.25% taker + 2x spread slippage per side; shorts also carry perp funding). Trades are the ones already simulated for the main/short gates; nothing is re-tuned.

## Rules (fixed in advance)

- Windows (entry time, ET): Asia 20:00-03:00 ET, London 03:00-08:00 ET, US open 08:00-12:00 ET, US afternoon 12:00-16:00 ET, US evening 16:00-20:00 ET, Weekday (Mon-Fri ET), Weekend (Sat-Sun ET).
- Selection: per fold, a window is picked on trades up to that fold's train_end only (train PF >= 1.1 and >= 100 trades), then scored on that fold's later test window. Folds: [('2022-12-31', '2023-12-31'), ('2023-12-31', '2024-12-31'), ('2024-12-31', '2025-12-05')].
- PASS: pooled OOS PF >= 1.1, >= 50 OOS trades, and fold PF >= 1.0 (after costs) in at least 2 of 3 folds. Holdout (after 2025-12-06) is scored with windows picked on all pre-holdout data and reported.
- Session x BTC regime cells are reported for reading only; they never choose anything.

## Multiple testing

- Variants scored: 78 (long + short, 1h / 15m / 15m_x2). Windows per variant: 7. **Selection tests: 546.** Plus 1111 session x regime cells (descriptive, n >= 50).
- **Passing session/variant combos at lab costs: 0.** At perp-style costs: 0.
- Luck control: the identical procedure on 100 copies with the session labels shuffled inside each period found 0.00 passes on average (95th pct 0, max 0). So a pass here would be unlikely to be luck.

## Pooled by session (all variants, OOS = folds 1-3; PF / avg net return per trade / n)

| side | tf | asia | london | us_open | us_pm | us_eve |
|---|---|---|---|---|---|---|
| long | 1h | 0.67 / -1.05% / 19200 | 0.63 / -1.14% / 13164 | 0.65 / -1.07% / 15459 | 0.79 / -0.61% / 16546 | 0.70 / -0.93% / 11680 |
| long | 15m | 0.46 / -0.99% / 79492 | 0.43 / -1.04% / 55224 | 0.46 / -1.00% / 58794 | 0.52 / -0.92% / 33453 | 0.50 / -0.93% / 44177 |
| long | 15m_x2 | 0.61 / -1.04% / 56510 | 0.64 / -0.94% / 38555 | 0.64 / -0.94% / 39503 | 0.65 / -0.99% / 21762 | 0.65 / -0.94% / 31301 |
| short | 1h | 0.71 / -0.89% / 18707 | 0.77 / -0.66% / 13339 | 0.71 / -0.84% / 17176 | 0.59 / -1.33% / 16655 | 0.70 / -0.90% / 11650 |
| short | 15m | 0.47 / -0.96% / 78428 | 0.47 / -0.91% / 56336 | 0.48 / -0.96% / 59528 | 0.47 / -1.03% / 34148 | 0.43 / -1.12% / 42873 |
| short | 15m_x2 | 0.60 / -1.04% / 55530 | 0.61 / -0.99% / 39281 | 0.62 / -1.01% / 40569 | 0.62 / -1.05% / 22304 | 0.54 / -1.30% / 29939 |

## Best windows by plain OOS PF (n >= 50), and what the walk-forward + holdout said

| variant | window | fixed OOS PF (n) | holdout PF (n) | picked on all train data | WF OOS PF (n), folds holding | pass |
|---|---|---|---|---|---|---|
| trend_pullback__fixed_2_5r@1h | us_pm | 1.53 (192) | 0.43 (100) | yes | 1.87 (60), 1/3 | no |
| short_vol_squeeze_fundcrowded__fixed_2_5r@1h | us_eve | 1.03 (77) | 1.23 (67) | no | 0.00 (0), 0/3 | no |
| vol_squeeze_fundneutral__fixed_2_5r@1h | us_pm | 1.02 (98) | 0.39 (46) | no | 0.00 (0), 0/3 | no |
| short_vol_squeeze_wide200__fixed_2_5r_tp_kept200@1h | london | 0.95 (807) | 0.82 (336) | no | 0.00 (0), 0/3 | no |
| short_vol_squeeze_wide150__fixed_2_5r_tp_kept150@1h | london | 0.95 (830) | 0.81 (345) | no | 0.00 (0), 0/3 | no |
| short_vol_squeeze_wide200__fixed_2_5r_tp_kept200@1h | us_eve | 0.94 (660) | 1.04 (334) | no | 0.00 (0), 0/3 | no |
| short_vol_squeeze_wide200__fixed_2_5r_tp_kept200@1h | asia | 0.93 (1086) | 1.01 (608) | no | 0.00 (0), 0/3 | no |
| short_vol_squeeze_wide150__fixed_2_5r_tp_kept150@1h | asia | 0.92 (1120) | 0.91 (623) | no | 0.00 (0), 0/3 | no |
| short_vol_squeeze_fundhigh__fixed_2_5r@1h | us_eve | 0.92 (156) | 1.17 (80) | no | 0.00 (0), 0/3 | no |
| short_vol_squeeze_fundcrowded__fixed_2_5r@1h | us_open | 0.92 (146) | 1.10 (73) | no | 0.00 (0), 0/3 | no |
| short_vol_squeeze_wide125__fixed_2_5r_tp_kept125@1h | london | 0.91 (845) | 0.78 (352) | no | 0.00 (0), 0/3 | no |
| short_vol_squeeze_fundcrowded__fixed_2_5r@1h | asia | 0.91 (118) | 0.89 (90) | no | 0.00 (0), 0/3 | no |
| short_vol_squeeze_fundhigh__fixed_2_5r@1h | asia | 0.91 (242) | 0.76 (111) | no | 0.00 (0), 0/3 | no |
| short_trend_pullback__fixed_2_5r@15m_x2 | us_pm | 0.90 (455) | 0.66 (501) | no | 0.00 (0), 0/3 | no |
| short_vol_squeeze__fixed_2_5r@1h | london | 0.90 (866) | 0.79 (358) | no | 0.00 (0), 0/3 | no |

## Session x BTC regime cells with OOS PF >= 1.1 (n >= 50) — descriptive only

| variant | cell | OOS PF (n) | holdout PF (n) |
|---|---|---|---|
| trend_pullback__fixed_2_5r@1h | us_pm|bull | 2.00 (129) | 0.51 (55) |
| short_trend_pullback__fixed_2_5r@15m_x2 | us_pm|chop | 1.54 (155) | 0.77 (151) |
| vol_squeeze_fundneutral__fixed_2_5r@15m_x2 | london|bear | 1.47 (116) | 0.38 (66) |
| mean_reversion_rsi2_bb__fixed_2_5r@1h | us_eve|bear | 1.29 (395) | 0.82 (477) |
| short_vol_squeeze_wide200__fixed_2_5r_tp_kept200@1h | london|chop | 1.20 (298) | 0.42 (125) |
| short_vol_squeeze_wide125__fixed_2_5r_tp_kept125@1h | london|chop | 1.19 (311) | 0.40 (133) |
| short_vol_squeeze_wide150__fixed_2_5r_tp_kept150@1h | london|chop | 1.19 (307) | 0.39 (131) |
| mean_reversion_rsi2_bb__fixed_2_5r@1h | us_pm|bull | 1.15 (813) | 0.77 (356) |
| short_vol_squeeze_wide200__fixed_2_5r_tp_kept200@1h | london|bull | 1.14 (310) | 0.99 (64) |
| short_vol_squeeze_fundcrowded__fixed_2_5r@1h | asia|bull | 1.13 (62) | 1.61 (34) |
| trend_pullback__fixed_2_5r@15m_x2 | us_pm|bear | 1.13 (50) | 0.72 (56) |

Cells >= 1.1 OOS: 11 of 1111; at that many cells a few are expected by chance.

## Entry hour (ET), pooled OOS, all variants

| hour ET | long avg / PF (n) | short avg / PF (n) |
|---|---|---|
| 00 | -1.17% / 0.51 (16672) | -1.00% / 0.57 (16078) |
| 01 | -1.23% / 0.49 (19657) | -0.83% / 0.62 (18235) |
| 02 | -1.19% / 0.48 (21929) | -0.91% / 0.57 (22766) |
| 03 | -0.83% / 0.61 (23427) | -1.06% / 0.52 (25133) |
| 04 | -1.09% / 0.51 (22701) | -0.86% / 0.59 (23026) |
| 05 | -1.13% / 0.51 (20790) | -0.86% / 0.60 (20217) |
| 06 | -0.96% / 0.57 (20296) | -0.87% / 0.60 (20045) |
| 07 | -1.09% / 0.54 (19729) | -0.86% / 0.60 (20535) |
| 08 | -0.98% / 0.56 (23995) | -0.99% / 0.55 (25502) |
| 09 | -0.96% / 0.57 (29621) | -0.97% / 0.57 (30158) |
| 10 | -1.00% / 0.56 (34216) | -0.90% / 0.60 (35100) |
| 11 | -1.02% / 0.58 (25924) | -0.98% / 0.59 (26513) |
| 12 | -0.94% / 0.61 (20695) | -1.11% / 0.56 (20713) |
| 13 | -0.89% / 0.63 (17562) | -1.03% / 0.59 (17521) |
| 14 | -0.84% / 0.66 (16835) | -1.15% / 0.53 (16639) |
| 15 | -0.79% / 0.66 (16669) | -1.13% / 0.55 (18234) |
| 16 | -0.80% / 0.66 (18536) | -1.09% / 0.56 (18575) |
| 17 | -0.72% / 0.67 (22560) | -1.33% / 0.47 (21977) |
| 18 | -1.11% / 0.52 (24345) | -1.08% / 0.54 (21378) |
| 19 | -1.07% / 0.54 (21717) | -1.11% / 0.52 (22532) |
| 20 | -0.91% / 0.60 (27014) | -1.10% / 0.52 (28235) |
| 21 | -0.85% / 0.62 (29446) | -1.05% / 0.55 (27309) |
| 22 | -0.91% / 0.60 (22200) | -0.88% / 0.60 (22885) |
| 23 | -0.99% / 0.56 (18284) | -1.03% / 0.56 (17157) |

## Live tape so far — EARLY, SMALL SAMPLE (direction only)

98 closed and 527 entered tape trades so far; entries are tagged with the ET session of the entry bar.

| side | session | closed n | win % | avg net | avg R | entries logged |
|---|---|---|---|---|---|---|
| long | asia | 25 | 0% | -1.78% | -1.53 | 120 |
| long | london | 0 | — | — | — | 0 |
| long | us_open | 0 | — | — | — | 0 |
| long | us_pm | 0 | — | — | — | 24 |
| long | us_eve | 71 | 3% | -1.81% | -1.21 | 319 |
| short | asia | 2 | 0% | -1.72% | -1.44 | 64 |
| short | london | 0 | — | — | — | 0 |
| short | us_open | 0 | — | — | — | 0 |
| short | us_pm | 0 | — | — | — | 0 |
| short | us_eve | 0 | — | — | — | 0 |

## Deployed session variants: 0

None passed, so none were added. The tape tags every trade of every variant with its ET session, so forward results accumulate by session for all 84 variants. A variant is added by listing it in `state/lab/session_variants.json` (the tape builds `<id>@<tf>~<session>`).
