# Hyperliquid funding/OI variants vs the champion (same window)

Free Hyperliquid public API. Same walk-forward gate as every other plugin (OOS profit factor >= 1.1 and n >= 50), plus the reserved holdout from 2025-12-06. The champion baseline below is the unmodified champion entry and exit, restricted to bars where Hyperliquid funding exists, so both columns cover the same coins and dates.

- Funding history used: 28 coins, 2023-06-04 to 2026-12-07 (first usable bar needs 72 hourly funding points to rank).
- Thresholds were fixed before looking: extreme = top decile of the coin's own 30 days, neutral = at or below its 30-day median, OI rising = up over 6 hours. Nothing was searched.
- Funding is read point-in-time (nothing newer than the signal bar's open). Coins not on Hyperliquid (GRT, BAT, XTZ) are not traded in this comparison.

## Out-of-sample (walk-forward test folds pooled)

| Strategy | Verdict | OOS n | Win rate | Avg ret | Profit factor | Hold n | Hold PF |
|---|---|---:|---:|---:|---:|---:|---:|
| champion, same window | baseline | 1522 | 30.2% | -0.5% | 0.82 | 1239 | 1.35 |
| `vol_squeeze_fundskip__fixed_2_5r` | FAIL | 1040 | 28.9% | -0.8% | 0.73 | 629 | 1.76 |
| `vol_squeeze_fundneutral__fixed_2_5r` | FAIL | 518 | 29.3% | -0.8% | 0.71 | 479 | 1.86 |
| `vol_squeeze_oirise__fixed_2_5r` | FAIL | 0 | — | — | — | 0 | — |

## Is the difference real? Paired bootstrap (variant PF minus champion PF, same resamples)

| Variant | Window | Kept n | Kept avg | Removed n | Removed avg | PF diff 90% CI | Chance variant PF is higher |
|---|---|---:|---:|---:|---:|---|---:|
| `vol_squeeze_fundskip__fixed_2_5r` | oos | 1002 | -0.8% | 520 | 0.0% | -0.16 to -0.02 | 2% |
| `vol_squeeze_fundskip__fixed_2_5r` | holdout | 576 | 1.6% | 663 | 0.3% | +0.13 to +0.56 | 100% |
| `vol_squeeze_fundneutral__fixed_2_5r` | oos | 451 | -0.8% | 1071 | -0.4% | -0.24 to +0.05 | 13% |
| `vol_squeeze_fundneutral__fixed_2_5r` | holdout | 413 | 1.7% | 826 | 0.5% | +0.12 to +0.70 | 99% |
| `vol_squeeze_oirise__fixed_2_5r` | oos | 0 | — | 1522 | -0.5% | n/a | n/a |
| `vol_squeeze_oirise__fixed_2_5r` | holdout | 0 | — | 1239 | 0.9% | n/a | n/a |

## Folds (profit factor by test year)

| Strategy | test to 2023-12-31 | test to 2024-12-31 | test to 2025-12-05 |
|---|---:|---:|---:|
| champion, same window | 0.74 (n=325) | 0.76 (n=541) | 0.92 (n=656) |
| `vol_squeeze_fundskip__fixed_2_5r` | 0.77 (n=254) | 0.61 (n=380) | 0.85 (n=406) |
| `vol_squeeze_fundneutral__fixed_2_5r` | 0.74 (n=149) | 0.58 (n=172) | 0.82 (n=197) |
| `vol_squeeze_oirise__fixed_2_5r` | — (n=0) | — (n=0) | — (n=0) |
