# Edge lab report (research only - no trades, no orders)

Generated 2026-12-08T12:34:47+00:00 UTC. Rules are frozen in `study/rules_ledger.json`; each rule is scored only on data recorded after its `defined_at` (walk-forward / out-of-sample). Verdict needs >= 30 OOS events in >= 30 distinct 15-minute windows, mean net > 0, t >= 2.5, and better than random same-time-of-day entries.

Costs (round trip): **lab_taker** 0.50% + Coinbase spread; **perp_taker** 0.10% + HL spread; **maker** 0.04%. Returns are on the Coinbase spot mid, entry 10 s after the signal bar closes. Funding is not charged (holds <= 4 h).

## What is collected, where

One collector on the droplet: `edge-collector.service`, code in `/opt/edge-lab/scripts/collector.py`. It runs as user `crypto` with MemoryMax 80M, Nice 10, CPUWeight 20 and Restart=on-failure. It uses free public websockets only, needs no keys and places no orders. It covers 16 coins: BTC ETH SOL DOGE XRP PEPE BONK DOT LINK AVAX SUI LTC ADA HYPE WIF AAVE.

| Feed | What | Used for |
|---|---|---|
| Coinbase Exchange `matches` + `level2_batch` (served as top-50 levels) | every spot trade (taker side), book | CVD, large prints, top-of-book and 10/50 bp depth imbalance, spot mid |
| Hyperliquid `trades`, `bbo`, `l2Book`, `activeAssetCtx` | perp trades, best bid/ask (~10/s), 20-level book (~10 s refresh), funding, OI, mark, oracle, premium | perp CVD, perp-vs-spot lead-lag, basis, funding/OI |
| OKX `liquidation-orders` (ALL swaps), `open-interest`, `funding-rate` | liquidations market-wide, OI USD, funding | liquidation cascades, OI |
| Bybit linear `allLiquidation.<coin>`, `tickers` | all liquidations for tracked coins, OI USD, funding, mark/index, bid/ask | liquidations, OI |

Output, aggregated only: `data/bars10s/` (one row per coin per 10 s), `data/px1s/` (each venue's mid per coin every second, for lead-lag) and `data/liqs/` (every liquidation, normalised to USD and to which side got liquidated). The previous day's files are gzipped after UTC midnight. Funding and OI history is reused read-only from the existing hl-collector archive, with no duplicate polling.

Venue access tested Dec 8, 2026:
- **Reachable:** Coinbase WS, HL WS, OKX WS (port 443) and OKX REST from both machines; Bybit WS.
- **Bybit REST:** 403 (CloudFront geoblock).
- **Binance futures:** the WS connects but sends nothing, and REST returns 451. Skipped.
- **Box only:** HL WS from the box is capped ("Cannot open more than 15 connections", shared IP), which is why everything runs on the droplet.

**Liquidations:** Hyperliquid has no public market-wide liquidation feed. Public `trades` carry no liquidation flag. The marker only exists on per-user `userFills` (`liquidation: {liquidatedUser, markPx, method: market|backstop}`). We use OKX (all swaps; OKX may sample at most about one order per instrument per second) and Bybit `allLiquidation` (all liquidations, pushed every 500 ms), plus HL OI drops as a proxy.

## Commands
- Watchdog, run from the box: `/workspace/edge-lab/scripts/watchdog.sh`. It restarts the collector if inactive, if the heartbeat is over 120 s, or if a feed has been silent over 300 s. It warns if droplet MemAvailable is under 200 MB, disk free is under 2 GB, or the collector is near its cap.
- Every-other-day review: `/workspace/edge-lab/scripts/run-review.sh`. It runs the watchdog, pulls data to the box, scores all rules, writes this report and copies it to `/opt/edge-lab/review/`. Add `--hist` to also refresh the historical check.
- Fallback if the droplet runs low on memory: `/workspace/edge-lab/scripts/box-collector.sh start|stop|status`.
- Rollback on the droplet: `systemctl disable --now edge-collector`. Nothing else on the droplet was changed.

## Historical check takeaways (Dec 8, 2026; IN-SAMPLE, hourly, see table below)
- At lab taker costs (about 0.55% round trip), nothing tested historically makes money. Costs alone sink every hourly signal.
- **Funding extremes (3.5 years of HL funding):** fading the crowd is roughly flat at 1–4 h. At 24 h and perp/maker costs it is slightly positive (+0.04% / +0.12% per trade vs about −0.1% / −0.02% random). Almost all of that comes from going *long when funding is very negative* (+0.14% / +0.22%). Shorting very positive funding loses (−0.29%): crowded longs keep running. The years are mixed (2024–25 positive, 2023 and 2026 negative). Weak, not an edge on its own.
- **Very negative funding plus OI rising at least 2% in 1 h, then go long (a short squeeze; OKX OI, last 30 days only):** +0.78% at 4 h and +2.3% at 24 h per trade at perp costs (t of about 2.4–2.8). That is only 64 events in about 45 distinct hours, mostly Dec 5–6, so it's one squeeze episode. It's the most promising lead and is the live rule S3, which gets judged only on new data.
- **OI up with price, then follow:** loses (−0.36% at 4 h, perp). **OI flush, then fade:** flat. **Coinbase premium spikes, then follow:** loses at every horizon.
- Order-flow and lead-lag ideas (CVD, book imbalance, large prints, perp-leads-spot, BTC-leads-alts) can't be backtested with free data, so they're only being judged live from now on.


## Live walk-forward results

| Rule | Defined (UTC) | OOS events | Verdict | Best 15m / 1h (perp_taker net %, t, baseline %) |
|---|---|---|---|---|
| S1_LIQ_CASCADE_FADE | 2026-12-08T12:26 | 0 | COLLECTING (0/30 OOS events, 0 windows) | - |
| S2_MKT_LIQ_CASCADE_FADE | 2026-12-08T12:26 | 0 | COLLECTING (0/30 OOS events, 0 windows) | - |
| S3_FUNDING_EXTREME_OI_UP | 2026-12-08T12:26 | 0 | COLLECTING (0/30 OOS events, 0 windows) | - |
| S4_OI_PRICE_FOLLOW | 2026-12-08T12:26 | 1 | COLLECTING (1/30 OOS events, 1 windows) | - |
| S5_OI_FLUSH_FADE | 2026-12-08T12:26 | 2 | COLLECTING (2/30 OOS events, 1 windows) | - |
| S6_CVD_DIVERGENCE | 2026-12-08T12:26 | 0 | COLLECTING (0/30 OOS events, 0 windows) | - |
| S7_BOOK_IMBALANCE_FLIP | 2026-12-08T12:26 | 1 | COLLECTING (1/30 OOS events, 1 windows) | - |
| S8_LARGE_PRINT_BURST | 2026-12-08T12:26 | 2 | COLLECTING (2/30 OOS events, 2 windows) | - |
| S9_BTC_LEADS_ALT | 2026-12-08T12:26 | 0 | COLLECTING (0/30 OOS events, 0 windows) | - |
| S10_PERP_LEADS_SPOT | 2026-12-08T12:34 | 0 | COLLECTING (0/30 OOS events, 0 windows) | - |
| S11_CB_PREMIUM_Z | 2026-12-08T12:26 | 0 | COLLECTING (0/30 OOS events, 0 windows) | - |
| S12_PERP_BASIS_FADE | 2026-12-08T12:26 | 0 | COLLECTING (0/30 OOS events, 0 windows) | - |

Full per-horizon, per-cost-tier numbers: `study/results.json`; every event: `study/events.csv`.

## Data coverage (hours of Coinbase book per coin)

BTC 0.31h, ETH 0.31h, SOL 0.31h, DOGE 0.31h, XRP 0.31h, PEPE 0.31h, BONK 0.31h, DOT 0.31h, LINK 0.31h, AVAX 0.31h, SUI 0.31h, LTC 0.31h, ADA 0.31h, HYPE 0.31h, WIF 0.31h, AAVE 0.31h

Baseline sampling modes: {'anytime': 27} ('anytime' = fewer than 30 same-time-of-day samples yet).
Liquidation events recorded: 181 (USD by venue: {'bybit': 442677.0, 'okx': 244610.0}).

## Historical check (IN-SAMPLE, labelled - not walk-forward)

Hourly bars, IN-SAMPLE history, causal thresholds; pooled across coins (n-weighted). Funding paid/received is included in perp_taker/maker for H1/H2a. Per-coin and per-year numbers: `study/historical.json`.

**H1 funding extreme -> fade the crowd** - HL hourly funding since May 2023 (PEPE/BONK last 365d); short when funding >= max(trailing-30d p99, 2.5e-5/h), long when <= trailing-30d p05 and negative; 8h cooldown.

| horizon | cost tier | events | mean net % | t | win % | random same-hour baseline net % | longs: n / net % | shorts: n / net % | by year net % |
|---|---|---|---|---|---|---|---|---|---|
| 1h | lab_taker | 6911 | -0.542 | -43.19 | 19.7 | -0.549 | 5388 / -0.524 | 1523 / -0.608 | {2023: -0.546, 2024: -0.515, 2025: -0.552, 2026: -0.552} |
| 1h | perp_taker | 6911 | -0.108 | -8.57 | 41.7 | -0.119 | 5388 / -0.091 | 1523 / -0.167 | {2023: -0.107, 2024: -0.079, 2025: -0.118, 2026: -0.119} |
| 1h | maker | 6911 | -0.028 | -2.2 | 47.3 | -0.039 | 5388 / -0.011 | 1523 / -0.087 | {2023: -0.027, 2024: 0.001, 2025: -0.038, 2026: -0.039} |
| 4h | lab_taker | 6910 | -0.547 | -22.81 | 32.1 | -0.546 | 5387 / -0.505 | 1523 / -0.698 | {2023: -0.626, 2024: -0.449, 2025: -0.603, 2026: -0.54} |
| 4h | perp_taker | 6910 | -0.098 | -4.09 | 46.4 | -0.116 | 5387 / -0.063 | 1523 / -0.223 | {2023: -0.16, 2024: 0.007, 2025: -0.158, 2026: -0.098} |
| 4h | maker | 6910 | -0.018 | -0.76 | 49.8 | -0.036 | 5387 / 0.017 | 1523 / -0.143 | {2023: -0.08, 2024: 0.087, 2025: -0.078, 2026: -0.018} |
| 24h | lab_taker | 6898 | -0.502 | -8.94 | 44.3 | -0.527 | 5375 / -0.364 | 1523 / -0.991 | {2023: -0.815, 2024: -0.322, 2025: -0.408, 2026: -0.592} |
| 24h | perp_taker | 6898 | +0.042 | 0.75 | 51.6 | -0.097 | 5375 / 0.136 | 1523 / -0.292 | {2023: -0.17, 2024: 0.262, 2025: 0.112, 2026: -0.091} |
| 24h | maker | 6898 | +0.122 | 2.17 | 53.0 | -0.017 | 5375 / 0.216 | 1523 / -0.212 | {2023: -0.09, 2024: 0.342, 2025: 0.192, 2026: -0.011} |

**H2a funding extreme + OI up >= 2% in 1h -> fade** - OKX 1H OI, last 30 days only (small sample).

| horizon | cost tier | events | mean net % | t | win % | random same-hour baseline net % | longs: n / net % | shorts: n / net % | by year net % |
|---|---|---|---|---|---|---|---|---|---|
| 1h | lab_taker | 66 | +0.001 | 0.01 | 47.0 | -0.548 | 65 / 0.019 | 1 / -1.155 | {2026: 0.001} |
| 1h | perp_taker | 66 | +0.437 | 2.12 | 62.1 | -0.118 | 65 / 0.455 | 1 / -0.718 | {2026: 0.437} |
| 1h | maker | 66 | +0.517 | 2.51 | 66.7 | -0.038 | 65 / 0.535 | 1 / -0.638 | {2026: 0.517} |
| 4h | lab_taker | 64 | +0.323 | 1.01 | 43.8 | -0.575 | 63 / 0.351 | 1 / -1.441 | {2026: 0.323} |
| 4h | perp_taker | 64 | +0.777 | 2.43 | 54.7 | -0.145 | 63 / 0.805 | 1 / -0.984 | {2026: 0.777} |
| 4h | maker | 64 | +0.857 | 2.68 | 56.2 | -0.065 | 63 / 0.885 | 1 / -0.904 | {2026: 0.857} |
| 24h | lab_taker | 63 | +1.726 | 2.13 | 60.3 | -0.665 | 62 / 1.806 | 1 / -3.244 | {2026: 1.726} |
| 24h | perp_taker | 63 | +2.298 | 2.82 | 65.1 | -0.235 | 62 / 2.378 | 1 / -2.65 | {2026: 2.298} |
| 24h | maker | 63 | +2.378 | 2.91 | 65.1 | -0.155 | 62 / 2.458 | 1 / -2.57 | {2026: 2.378} |

**H2b OI up >= 1% & price move >= 0.5% in 1h -> follow** - last 30 days only.

| horizon | cost tier | events | mean net % | t | win % | random same-hour baseline net % | longs: n / net % | shorts: n / net % | by year net % |
|---|---|---|---|---|---|---|---|---|---|
| 1h | lab_taker | 608 | -0.597 | -11.47 | 27.3 | -0.550 | 327 / -0.517 | 281 / -0.689 | {2026: -0.597} |
| 1h | perp_taker | 608 | -0.167 | -3.21 | 43.3 | -0.120 | 327 / -0.087 | 281 / -0.259 | {2026: -0.167} |
| 1h | maker | 608 | -0.087 | -1.67 | 46.4 | -0.040 | 327 / -0.007 | 281 / -0.179 | {2026: -0.087} |
| 4h | lab_taker | 606 | -0.787 | -8.0 | 34.8 | -0.559 | 325 / -0.84 | 281 / -0.725 | {2026: -0.787} |
| 4h | perp_taker | 606 | -0.357 | -3.63 | 43.6 | -0.129 | 325 / -0.41 | 281 / -0.295 | {2026: -0.357} |
| 4h | maker | 606 | -0.277 | -2.81 | 45.7 | -0.049 | 325 / -0.33 | 281 / -0.215 | {2026: -0.277} |
| 24h | lab_taker | 592 | -0.473 | -1.92 | 44.1 | -0.559 | 316 / -1.128 | 276 / 0.277 | {2026: -0.473} |
| 24h | perp_taker | 592 | -0.043 | -0.18 | 46.6 | -0.129 | 316 / -0.698 | 276 / 0.707 | {2026: -0.043} |
| 24h | maker | 592 | +0.037 | 0.15 | 47.6 | -0.049 | 316 / -0.618 | 276 / 0.787 | {2026: 0.037} |

**H2c OI down >= 1% & price move >= 0.5% in 1h -> fade (flush)** - last 30 days only.

| horizon | cost tier | events | mean net % | t | win % | random same-hour baseline net % | longs: n / net % | shorts: n / net % | by year net % |
|---|---|---|---|---|---|---|---|---|---|
| 1h | lab_taker | 787 | -0.415 | -7.9 | 30.7 | -0.550 | 449 / -0.415 | 338 / -0.415 | {2026: -0.415} |
| 1h | perp_taker | 787 | +0.015 | 0.29 | 48.5 | -0.120 | 449 / 0.015 | 338 / 0.015 | {2026: 0.015} |
| 1h | maker | 787 | +0.095 | 1.81 | 51.8 | -0.040 | 449 / 0.095 | 338 / 0.095 | {2026: 0.095} |
| 4h | lab_taker | 787 | -0.421 | -4.24 | 42.4 | -0.552 | 449 / -0.402 | 338 / -0.446 | {2026: -0.421} |
| 4h | perp_taker | 787 | +0.009 | 0.09 | 50.8 | -0.122 | 449 / 0.028 | 338 / -0.016 | {2026: 0.009} |
| 4h | maker | 787 | +0.089 | 0.9 | 52.5 | -0.042 | 449 / 0.108 | 338 / 0.064 | {2026: 0.089} |
| 24h | lab_taker | 774 | -0.887 | -3.98 | 44.7 | -0.563 | 440 / -1.647 | 334 / 0.113 | {2026: -0.887} |
| 24h | perp_taker | 774 | -0.457 | -2.05 | 47.9 | -0.133 | 440 / -1.217 | 334 / 0.543 | {2026: -0.457} |
| 24h | maker | 774 | -0.377 | -1.69 | 48.3 | -0.053 | 440 / -1.137 | 334 / 0.623 | {2026: -0.377} |

**H3 Coinbase premium z >= 2.5 vs trailing 7d -> follow** - Coinbase USD vs OKX USDT-swap closes, last 365 days.

| horizon | cost tier | events | mean net % | t | win % | random same-hour baseline net % | longs: n / net % | shorts: n / net % | by year net % |
|---|---|---|---|---|---|---|---|---|---|
| 1h | lab_taker | 2472 | -0.554 | -32.04 | 18.7 | -0.550 | 1149 / -0.569 | 1323 / -0.54 | {2025: -0.467, 2026: -0.561} |
| 1h | perp_taker | 2472 | -0.124 | -7.15 | 38.5 | -0.120 | 1149 / -0.139 | 1323 / -0.11 | {2025: -0.037, 2026: -0.131} |
| 1h | maker | 2472 | -0.044 | -2.52 | 44.5 | -0.040 | 1149 / -0.059 | 1323 / -0.03 | {2025: 0.043, 2026: -0.051} |
| 4h | lab_taker | 2470 | -0.563 | -16.18 | 30.2 | -0.547 | 1147 / -0.543 | 1323 / -0.58 | {2025: -0.32, 2026: -0.582} |
| 4h | perp_taker | 2470 | -0.133 | -3.81 | 44.0 | -0.117 | 1147 / -0.113 | 1323 / -0.15 | {2025: 0.11, 2026: -0.152} |
| 4h | maker | 2470 | -0.053 | -1.51 | 47.8 | -0.037 | 1147 / -0.033 | 1323 / -0.07 | {2025: 0.19, 2026: -0.072} |
| 24h | lab_taker | 2458 | -0.611 | -7.22 | 40.5 | -0.543 | 1135 / -0.662 | 1323 / -0.567 | {2025: -0.798, 2026: -0.596} |
| 24h | perp_taker | 2458 | -0.181 | -2.14 | 45.9 | -0.113 | 1135 / -0.232 | 1323 / -0.137 | {2025: -0.368, 2026: -0.166} |
| 24h | maker | 2458 | -0.101 | -1.19 | 46.8 | -0.033 | 1135 / -0.152 | 1323 / -0.057 | {2025: -0.288, 2026: -0.086} |


## Rules (frozen)

- **S1_LIQ_CASCADE_FADE** v1 (defined 2026-12-08T12:26:01+00:00): Coin liquidations (OKX+Bybit) on one side >= floor in last 5 min and >= 3x the other side -> fade (long after long-liq cascade, short after short-liq cascade).
- **S2_MKT_LIQ_CASCADE_FADE** v1 (defined 2026-12-08T12:26:01+00:00): Market-wide liquidations (all OKX swaps + Bybit tracked coins) of one side >= $5M in 5 min and >= 3x other side -> fade on every tracked coin.
- **S3_FUNDING_EXTREME_OI_UP** v1 (defined 2026-12-08T12:26:01+00:00): HL funding >= max(coin p99 of last 365d, 2.5e-5/h) and total OI (HL+Bybit+OKX USD) up >= 2% over 1h -> short (crowded longs). Funding <= coin p05 and OI up >= 2%/1h -> long (crowded shorts, squeeze).
- **S4_OI_PRICE_FOLLOW** v1 (defined 2026-12-08T12:26:01+00:00): 15m: OI up >= 1% and price moves >= 0.5% -> follow the price move (new positions opening in that direction).
- **S5_OI_FLUSH_FADE** v1 (defined 2026-12-08T12:26:01+00:00): 15m: OI down >= 1% and price moves >= 0.5% -> fade the move (forced closing/liquidation flush).
- **S6_CVD_DIVERGENCE** v1 (defined 2026-12-08T12:26:01+00:00): 15m price change >= 1.5x trailing-4h sigma of 15m changes (min 0.3%) while 15m CVD (Coinbase+HL taker buy-sell USD) has the opposite sign -> trade against the price move.
- **S7_BOOK_IMBALANCE_FLIP** v1 (defined 2026-12-08T12:26:01+00:00): Coinbase depth imbalance within 10 bps (bid-ask)/(bid+ask): prior 1-min mean <= -0.4 and now >= +0.4 -> long; mirror -> short.
- **S8_LARGE_PRINT_BURST** v1 (defined 2026-12-08T12:26:01+00:00): 1-min net large prints (Coinbase+HL, large = $100k BTC/ETH, $50k SOL/XRP/DOGE/HYPE, $20k others) >= 3x the large-trade size -> follow.
- **S9_BTC_LEADS_ALT** v1 (defined 2026-12-08T12:26:01+00:00): Alts only: BTC Coinbase mid 1-min return >= +0.30% while the alt's 1-min return <= +0.10% -> long the alt (catch-up); mirror -> short.
- **S10_PERP_LEADS_SPOT** v2 (defined 2026-12-08T12:34:04+00:00): HL perp mid 30s return minus Coinbase spot mid 30s return >= max(0.15%, 1.5x Coinbase spread) -> long spot; mirror -> short. (v2: spread floor added so coarse-tick coins like PEPE/BONK don't fire on tick noise.)
- **S11_CB_PREMIUM_Z** v1 (defined 2026-12-08T12:26:01+00:00): Coinbase premium (cb mid / HL mid - 1) z-score vs trailing 6h >= +2.5 -> long (US spot demand); <= -2.5 -> short. Needs >= 1h history.
- **S12_PERP_BASIS_FADE** v1 (defined 2026-12-08T12:26:01+00:00): HL premium (perp vs oracle) z-score vs trailing 6h >= +2.5 -> short (over-eager perp longs); <= -2.5 -> long.
