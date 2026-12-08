# Trailing-stop + time-limit exits, new entries, random controls — 2026-12-08T13:14:39Z

Idea: the rival Claude bot has a flat 4% stop, no fixed take-profit, a trailing stop and a give-up-after-N-hours rule. Coinbase trade-built bars only; signal on bar close, fill at the next open less taker fee and slippage (shorts: plus perp funding); walk-forward OOS 2023 – 2025-12-05, holdout after. PASS = OOS PF >= 1.1 and >= 50 trades. ROBUST also needs fold PF >= 1.0 in 2 of 3 folds and holdout PF >= 1.0.

Exit settings (fixed in advance, nothing swept): `x_s4_p3_t12` 4% flat stop, 3% trail, give up at 12h if under +1%; `x_s4_p3_t48` the same with 48h; `x_atr_r1_t24` 2.5 ATR stop, trail starts at +1R and follows 1R behind the peak, 24h; `x_atr_r1_t48` the same with 48h. No take-profit, 96h hard cap. Costs: lab = 0.25% taker + 2x spread slippage per side; perp = 0.05% taker + 1x spread (futures-style).

## Do trailing + time-limit exits beat the fixed 2.5R target? (lab costs)

- 112 exit variants (7 long + 7 short entries x 4 settings x 2 timeframes). Same entry, fixed 2.5R exit as baseline.
- Median OOS PF: new exits 0.46 vs fixed 0.53; beat their own baseline in **8 of 112**.
- PASS: 0 of 112 exit variants; robust 0.

| setting | median OOS PF | median baseline PF | beat baseline | pass | stopped out at a loss (OOS share) |
|---|---|---|---|---|---|
| x_s4_p3_t12 | 0.43 | 0.53 | 0/28 | 0 | 51% |
| x_s4_p3_t48 | 0.48 | 0.53 | 8/28 | 0 | 69% |
| x_atr_r1_t24 | 0.41 | 0.53 | 0/28 | 0 | 62% |
| x_atr_r1_t48 | 0.45 | 0.53 | 0/28 | 0 | 67% |

Fixed 2.5R baseline (same entries, lab costs): median share of trades stopped out at a loss 66% (range 61% – 70%).

## Do trailing + time-limit exits beat the fixed 2.5R target? (perp costs)

- 112 exit variants (7 long + 7 short entries x 4 settings x 2 timeframes). Same entry, fixed 2.5R exit as baseline.
- Median OOS PF: new exits 0.75 vs fixed 0.79; beat their own baseline in **27 of 112**.
- PASS: 2 of 112 exit variants; robust 1.

| setting | median OOS PF | median baseline PF | beat baseline | pass | stopped out at a loss (OOS share) |
|---|---|---|---|---|---|
| x_s4_p3_t12 | 0.74 | 0.79 | 7/28 | 1 | 47% |
| x_s4_p3_t48 | 0.79 | 0.79 | 15/28 | 1 | 63% |
| x_atr_r1_t24 | 0.72 | 0.79 | 2/28 | 0 | 52% |
| x_atr_r1_t48 | 0.73 | 0.79 | 3/28 | 0 | 56% |

Fixed 2.5R baseline (same entries, perp costs): median share of trades stopped out at a loss 66% (range 61% – 70%).

## Passing variants (lab costs)

| variant | group | OOS n | OOS PF | holdout PF | folds PF>=1 | same entry fixed 2.5R PF | robust |
|---|---|---|---|---|---|---|---|
| `bounce_drop8__fixed_2_5r@1h` | newentry | 1292 | 1.19 | 0.83 | 2/3 | — | no |

## Passing variants (perp costs)

| variant | group | OOS n | OOS PF | holdout PF | folds PF>=1 | same entry fixed 2.5R PF | robust |
|---|---|---|---|---|---|---|---|
| `bounce_drop8__fixed_2_5r@1h` | newentry | 1292 | 1.36 | 0.97 | 3/3 | — | no |
| `bounce_drop8__x_atr_r1_t48@1h` | newentry | 1321 | 1.28 | 1.13 | 2/3 | — | yes |
| `bounce_drop8__fixed_2_5r@15m` | newentry | 866 | 1.24 | 1.25 | 3/3 | — | yes |
| `trend_pullback__x_s4_p3_t48@1h` | exitvar | 835 | 1.20 | 1.00 | 3/3 | 0.99 | yes |
| `bounce_drop8__x_atr_r1_t24@1h` | newentry | 1324 | 1.19 | 1.21 | 1/3 | — | no |
| `trend_pullback__x_s4_p3_t12@1h` | exitvar | 836 | 1.18 | 0.97 | 3/3 | 0.99 | no |
| `bounce_drop8__x_atr_r1_t48@15m` | newentry | 879 | 1.13 | 1.42 | 3/3 | — | yes |
| `bounce_drop8__x_atr_r1_t24@15m` | newentry | 879 | 1.11 | 1.45 | 3/3 | — | yes |

## New entries (lab costs): bounce after an 8% drop (long), fade a +2.9% / 5-candle spike on 2.3x volume (short, Claude S120820)

| variant | OOS n | OOS PF | holdout PF | folds | pass | robust |
|---|---|---|---|---|---|---|
| `bounce_drop8__fixed_2_5r@15m` | 866 | 1.08 | 1.08 | 2/3 | no | no |
| `bounce_drop8__x_atr_r1_t48@15m` | 879 | 0.93 | 1.18 | 1/3 | no | no |
| `bounce_drop8__x_atr_r1_t24@15m` | 879 | 0.91 | 1.19 | 1/3 | no | no |
| `bounce_drop8__x_s4_p3_t12@15m` | 907 | 0.60 | 0.80 | 0/3 | no | no |
| `bounce_drop8__x_s4_p3_t48@15m` | 907 | 0.60 | 0.80 | 0/3 | no | no |
| `bounce_drop8__fixed_2_5r@1h` | 1292 | 1.19 | 0.83 | 2/3 | **PASS** | no |
| `bounce_drop8__x_atr_r1_t48@1h` | 1321 | 1.08 | 0.91 | 1/3 | no | no |
| `bounce_drop8__x_atr_r1_t24@1h` | 1324 | 0.99 | 0.94 | 1/3 | no | no |
| `bounce_drop8__x_s4_p3_t12@1h` | 1387 | 0.72 | 0.67 | 0/3 | no | no |
| `bounce_drop8__x_s4_p3_t48@1h` | 1387 | 0.71 | 0.68 | 0/3 | no | no |
| `short_fade_spike29__fixed_2_5r@15m` | 17862 | 0.60 | 0.69 | 0/3 | no | no |
| `short_fade_spike29__x_atr_r1_t48@15m` | 20407 | 0.48 | 0.57 | 0/3 | no | no |
| `short_fade_spike29__x_atr_r1_t24@15m` | 20434 | 0.47 | 0.57 | 0/3 | no | no |
| `short_fade_spike29__x_s4_p3_t48@15m` | 20872 | 0.44 | 0.52 | 0/3 | no | no |
| `short_fade_spike29__x_s4_p3_t12@15m` | 20872 | 0.43 | 0.51 | 0/3 | no | no |
| `short_fade_spike29__fixed_2_5r@1h` | 12051 | 0.69 | 0.81 | 0/3 | no | no |
| `short_fade_spike29__x_atr_r1_t48@1h` | 13860 | 0.59 | 0.68 | 0/3 | no | no |
| `short_fade_spike29__x_atr_r1_t24@1h` | 14071 | 0.56 | 0.66 | 0/3 | no | no |
| `short_fade_spike29__x_s4_p3_t48@1h` | 15137 | 0.49 | 0.56 | 0/3 | no | no |
| `short_fade_spike29__x_s4_p3_t12@1h` | 15137 | 0.47 | 0.54 | 0/3 | no | no |

## New entries (perp costs): bounce after an 8% drop (long), fade a +2.9% / 5-candle spike on 2.3x volume (short, Claude S120820)

| variant | OOS n | OOS PF | holdout PF | folds | pass | robust |
|---|---|---|---|---|---|---|
| `bounce_drop8__fixed_2_5r@15m` | 866 | 1.24 | 1.25 | 3/3 | **PASS** | yes |
| `bounce_drop8__x_atr_r1_t48@15m` | 879 | 1.13 | 1.42 | 3/3 | **PASS** | yes |
| `bounce_drop8__x_atr_r1_t24@15m` | 879 | 1.11 | 1.45 | 3/3 | **PASS** | yes |
| `bounce_drop8__x_s4_p3_t12@15m` | 907 | 0.92 | 1.31 | 1/3 | no | no |
| `bounce_drop8__x_s4_p3_t48@15m` | 907 | 0.90 | 1.31 | 1/3 | no | no |
| `bounce_drop8__fixed_2_5r@1h` | 1292 | 1.36 | 0.97 | 3/3 | **PASS** | no |
| `bounce_drop8__x_atr_r1_t48@1h` | 1321 | 1.28 | 1.13 | 2/3 | **PASS** | yes |
| `bounce_drop8__x_atr_r1_t24@1h` | 1324 | 1.19 | 1.21 | 1/3 | **PASS** | no |
| `bounce_drop8__x_s4_p3_t12@1h` | 1387 | 1.05 | 1.03 | 2/3 | no | no |
| `bounce_drop8__x_s4_p3_t48@1h` | 1387 | 1.04 | 1.03 | 2/3 | no | no |
| `short_fade_spike29__fixed_2_5r@15m` | 17862 | 0.78 | 0.93 | 0/3 | no | no |
| `short_fade_spike29__x_atr_r1_t48@15m` | 20407 | 0.71 | 0.88 | 0/3 | no | no |
| `short_fade_spike29__x_atr_r1_t24@15m` | 20434 | 0.70 | 0.88 | 0/3 | no | no |
| `short_fade_spike29__x_s4_p3_t48@15m` | 20872 | 0.70 | 0.84 | 0/3 | no | no |
| `short_fade_spike29__x_s4_p3_t12@15m` | 20872 | 0.69 | 0.84 | 0/3 | no | no |
| `short_fade_spike29__fixed_2_5r@1h` | 12051 | 0.83 | 1.00 | 0/3 | no | no |
| `short_fade_spike29__x_atr_r1_t48@1h` | 13860 | 0.77 | 0.90 | 0/3 | no | no |
| `short_fade_spike29__x_atr_r1_t24@1h` | 14071 | 0.75 | 0.89 | 0/3 | no | no |
| `short_fade_spike29__x_s4_p3_t48@1h` | 15137 | 0.74 | 0.85 | 0/3 | no | no |
| `short_fade_spike29__x_s4_p3_t12@1h` | 15137 | 0.73 | 0.84 | 0/3 | no | no |

## Random-entry controls (same entry hours as the lab, same exits)

| variant | lab OOS n | lab OOS PF | lab holdout PF | perp OOS PF | perp holdout PF |
|---|---|---|---|---|---|
| `random_entry__fixed_2_5r@15m` | 5235 | 0.50 | 0.43 | 0.77 | 0.71 |
| `random_entry__fixed_2_5r@1h` | 4845 | 0.64 | 0.53 | 0.82 | 0.69 |
| `random_entry__x_atr_r1_t24@15m` | 5322 | 0.40 | 0.32 | 0.75 | 0.66 |
| `random_entry__x_atr_r1_t24@1h` | 5126 | 0.54 | 0.48 | 0.79 | 0.73 |
| `random_entry__x_atr_r1_t48@15m` | 5315 | 0.41 | 0.33 | 0.75 | 0.67 |
| `random_entry__x_atr_r1_t48@1h` | 5049 | 0.59 | 0.51 | 0.83 | 0.75 |
| `random_entry__x_s4_p3_t12@15m` | 5227 | 0.43 | 0.39 | 0.75 | 0.70 |
| `random_entry__x_s4_p3_t12@1h` | 5269 | 0.41 | 0.39 | 0.71 | 0.69 |
| `random_entry__x_s4_p3_t48@15m` | 5134 | 0.49 | 0.44 | 0.80 | 0.73 |
| `random_entry__x_s4_p3_t48@1h` | 5167 | 0.50 | 0.47 | 0.79 | 0.75 |
| `short_random_entry__fixed_2_5r@15m` | 5207 | 0.53 | 0.48 | 0.82 | 0.80 |
| `short_random_entry__fixed_2_5r@1h` | 4848 | 0.66 | 0.79 | 0.84 | 1.04 |
| `short_random_entry__x_atr_r1_t24@15m` | 5308 | 0.38 | 0.31 | 0.72 | 0.66 |
| `short_random_entry__x_atr_r1_t24@1h` | 5183 | 0.52 | 0.60 | 0.77 | 0.91 |
| `short_random_entry__x_atr_r1_t48@15m` | 5302 | 0.38 | 0.31 | 0.72 | 0.66 |
| `short_random_entry__x_atr_r1_t48@1h` | 5095 | 0.54 | 0.63 | 0.77 | 0.93 |
| `short_random_entry__x_s4_p3_t12@15m` | 5238 | 0.43 | 0.36 | 0.77 | 0.69 |
| `short_random_entry__x_s4_p3_t12@1h` | 5346 | 0.44 | 0.43 | 0.78 | 0.79 |
| `short_random_entry__x_s4_p3_t48@15m` | 5150 | 0.49 | 0.45 | 0.82 | 0.78 |
| `short_random_entry__x_s4_p3_t48@1h` | 5238 | 0.49 | 0.52 | 0.79 | 0.88 |

Judging rule: a strategy counts only if its OOS PF beats the random control of the same side, timeframe and exit by a clear margin (random OOS PF is the cost-drag floor: with fees this high even random entries lose).

## Multiple testing

- 148 variants gated at each cost level (112 exit variants, 20 new-entry, 16 random-entry controls with these exits; plus 4 random controls with the fixed exit gated separately). At lab costs 1 pass; at perp costs 8 pass (5 robust). None of the 16 random controls passes at either cost level, so the pass bar is not trivially cleared by luck, but the bounce variants are one entry tested through several exits (not independent), and 15m and 1h are the same idea on different bars.

