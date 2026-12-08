# Grok crypto lab + research data export (data only, no code)

Exported 2026-12-08 ~13:35 UTC (08:35 ET). Paper/research data only. Everything here is read-only history; nothing in this zip places orders.

**Timestamps:** every `*_utc` column is ISO-8601 UTC (`...Z`). Columns named `t`, `ts`, `*_ms`, `follow_t`, `open_time`, `close_time` in the Hyperliquid and edge-lab files are **Unix epoch milliseconds** (edge-lab `bars10s`/`px1s` `ts` is **epoch seconds**). A few HL report lines say "EST" (UTC-5).
**Percent columns:** columns ending `_pct` are in percent (1.5 = +1.5%). Unsuffixed return columns copied from source databases (`net_return` in raw journals, `fwd4h`, `ret_1h`, meme `fwd_*`, `follow_ret_*`) are **fractions** (0.015 = +1.5%).
**Returns/sign:** all "forward"/"net" returns in the HL and edge studies are signed in the trade's direction (positive = the trade made money).

---

## 1. Strategy-lab tape (live, every-signal forward paper test)

Files: `tape_trades.csv`, `tape_partial_exits.csv`, `tape_meta.json`

The tape records **every** signal of every strategy as a virtual **$100** trade: no capital limits, no position caps, and no orders. Only one tape trade per strategy × timeframe × venue × coin can be open at once, so a repeat signal while one is open is skipped. Coverage: entries from 2026-12-07 21:01 UTC to 2026-12-08 13:15 UTC. Shorts were added 2026-12-08 02:46 UTC. Open-trade snapshot taken 2026-12-08 13:27:24 UTC.

- 2,029 trades: **656 closed** (356 long, 300 short) and **1,373 open** (871 long, 502 short). By venue: 1,440 Coinbase, 589 Alpaca.
- 80 strategy variants: 14 long + 14 short base strategies × 3 timeframes. Ids look like `short_vol_squeeze__fixed_2_5r@15m_x2` = base strategy `short_vol_squeeze__fixed_2_5r`, timeframe `15m_x2`.
- Timeframes: `1h` = the strategy as it runs today. `15m` = same bar-count lookbacks on 15m bars, with the strategy's own ATR stop on 15m ATR and holds scaled to the same number of bars. `15m_x2` = like `15m`, but stop/trail distance ×2 and holds ×0.5. Defined in `tape_meta.json`.
- **Important:** variants are highly correlated. The same coin/time often appears in several variants (e.g. 15m and 15m_x2, and the funding-filter versions). Treat rows as overlapping samples, not independent trades.

### `tape_trades.csv` columns
| column | meaning |
|---|---|
| trade_id | `strategy_id|venue|coin|entry_time` |
| status | `closed` or `open` (open = still running at the snapshot) |
| side | `long` or `short`. Trades recorded before shorts were added have no side field and are `long`. |
| strategy_id, base_strategy, timeframe | variant id, base strategy, `1h` / `15m` / `15m_x2` |
| venue | `coinbase` (107 coins, Coinbase trade-built data) or `alpaca` (31 coins) |
| coin | e.g. `BTC/USD` |
| signal_time_utc | open time of the bar whose close produced the signal |
| entry_time_utc | when the tape entered (a few seconds to ~1.5 min after the signal bar closed) |
| entry_et_hour, entry_session, entry_daytype | entry time in US Eastern (DST-aware). Sessions: `asia` 20:00–03:00 ET, `london` 03:00–08:00, `us_open` 08:00–12:00, `us_pm` 12:00–16:00, `us_eve` 16:00–20:00. daytype: `weekday`/`weekend` by ET calendar day. Older records were re-derived from entry_time. |
| exit_time_utc, hold_hours | exit time; hours held (for open trades: hours from entry to the snapshot) |
| signal_or_bar_px | raw reference price at entry, before spread/fee |
| entry_fill_px | **simulated fill price including 0.25% taker fee**. Long: buy at the live **ask** × 1.0025. Short: sell at the live **bid** × 0.9975. |
| entry_fill_src | `ask` / `bid` = live quote younger than 30 s. `mid_plus_slip` / `mid_minus_slip` = no fresh quote, so mid ± a modeled per-coin slippage was used (flagged degraded). |
| degraded_fill | true = some fill in the trade used a modeled price instead of a live bid/ask (683 of 2,029) |
| spread_bps_at_entry | bid/ask spread in basis points at entry, when a live quote existed |
| stop_px, take_profit_px | initial stop and take-profit price (blank TP for trailing/time exits) |
| risk_pct | distance from entry to initial stop as a fraction of entry price |
| exit_px | raw exit price (before fee) |
| exit_fill_px, exit_fill_src | last exit leg's fill price incl. fee, and its source (`bid` for long exits, `ask` for short covers, `model_price` = modeled) |
| exit_reason | `stop`, `tp` (take-profit), `time` (max-hold time stop) |
| n_exit_legs | number of exit fills (2 = partial take-profit + runner) |
| partial_taken | true if part of the position was taken at the partial target (1.5R) |
| net_return_pct | **net return after fees and spread on both sides, plus funding for shorts, in %** of entry cost. For partial trades it's weighted across legs. |
| pnl_usd_on_100 | net P&L in USD on the $100 virtual notional |
| r_multiple | net return ÷ initial risk (risk = entry to initial stop) |
| funding_pct | short trades only: perp funding accrued over the hold, in % (+ = shorts received). Source: Hyperliquid hourly funding where the coin is listed, else a default of −0.001%/h (shorts pay). `funding_src`: `hl`, `default`, `mixed`. |
| mae_pct, mfe_pct | max adverse / max favorable excursion from entry, % (positive numbers; price terms, before costs) |
| last_px_open | last seen price for open trades (no unrealized P&L computed) |
| regime_key | `trend|vol|risk`, e.g. `chop|low|risk_on`. trend: trend_up / trend_down / chop. vol: low/mid/high from ATR quantiles (≤30% low, ≥70% high). risk: risk_on/risk_off from BTC vs its slow EMA and EMA slope. |
| regime_btc | BTC bull/bear/chop (shorts-era tag: BTC 1h close vs 7-day EMA and 24h EMA slope ±0.3%) |
| regime_session_old | older 3-bucket session label inside the regime tag (asia/europe/us). Use `entry_session` instead. |
| feat_atr, feat_adx, feat_rsi, feat_rsi2, feat_vol_ratio, feat_ema_slope | indicator values at the signal bar: ATR (price units), ADX(14), RSI(14), RSI(2), volume ÷ average volume, EMA slope |
| feat_fund_pct30 | percentile (0–1) of the coin's current Hyperliquid hourly funding within its trailing 30 days (1 = highest) |

### `tape_partial_exits.csv` (14 rows)
Partial take-profit events (1.5R partial): `time_utc, strategy_id, venue, coin, px` (raw price), `qty` (virtual quantity), `reason`. The final closed row in `tape_trades.csv` already includes these legs in `net_return_pct`.

### Tape cost assumptions
- Taker fee 0.25% per side (Alpaca tier-1 taker), baked into fill prices.
- Live bid/ask used when the quote is < 30 s old; otherwise mid ± modeled slippage by coin bucket (majors 8 bps, mid 20, meme 40, thin 80 bps).
- Shorts: entry at bid, cover at ask, plus modeled hourly funding as above.
- Take-profits on tape trades are confirmed on the real bid (long) / ask (short), not bar highs.

---

## 2. Backtest gate reports: `backtest_reports/`
Markdown/JSON summaries of walk-forward backtests. Standard gate: **PASS = out-of-sample (OOS) profit factor ≥ 1.1 and ≥ 50 OOS trades**. The reserved holdout (from 2025-12-06) is shown but not graded. "Folds" = 3 walk-forward folds. Cells like `1.20 (85)` = PF (trades).

| file | content |
|---|---|
| SUMMARY.md | original 1h gate on **Alpaca bars**. Its passes are inflated (see DATA_QUALITY_VERDICT). |
| WIDE_GATE.md (+ .preliminary.md) | wide universe (107 Coinbase coins + 31 Alpaca) and 15m versions |
| SHORT_GATE.md | short mirror strategies, Coinbase bars, lab costs (0.25% taker + 2× spread slippage per side) + funding |
| SHORT_GATE_PERP_COSTS.md | same shorts at perp-style costs (0.05% taker + 1× spread per side) + funding; long strategies shown for reference |
| SESSION_GATE.md | time-of-day gate: 7 ET windows (5 sessions + weekday + weekend), windows picked on train folds only |
| MONTE_CARLO.md/.json | Monte Carlo stress test (day-block resample + shuffle, 2,000 paths) of 78 long/short variants at lab and perp costs |
| EXITS_GATE.md, EXITS_MONTE_CARLO.* | trailing-stop + time-limit exits (idea borrowed from the Claude bot), new entries, random-entry controls |
| STOP_WIDTH.md/.json | stop-width study |
| HL_COMPARE.md/.json | Hyperliquid funding/OI feature comparison for entries |
| DATA_QUALITY_VERDICT.md, DATA_CHECK_ALPACA_VS_COINBASE.md | why Alpaca crypto bars mislead (see caveats) |
| `<strategy>__<exit>.md/.json` | per-strategy gate detail |

No per-trade backtest CSVs existed as files (they live in internal caches), so only summaries are included.

Cost assumptions in the reports: **lab costs** = 0.25% taker + slippage of 2× measured spread per side; **perp costs** = 0.05% taker + 1× spread per side. Shorts add Hyperliquid hourly funding (default −0.001%/h for unlisted coins).

---

## 3. Live crypto paper bot: `live_paper_bot/live_paper_bot_trades.csv` (5 rows)
The actual paper-trading bot (starting $500, ~$150 per trade, long only, Alpaca paper). Account and order IDs removed.
Columns: trade_no, coin, strategy, status (`closed` / `open` / `not_filled`), entry_time_utc, entry_px, qty, notional_usd, stop_px, take_profit_px, entry_chart_score / entry_structure_score / entry_news_score (bot's entry scores), exit_time_utc, exit_px, exit_reason, return_pct, pnl_usd, unrealized_pct_at_snapshot (snapshot 2026-12-08 13:15 UTC), note.
1 closed trade (ONDO, stop, −4.76%), 3 open (BONK, DOT, PEPE), 1 HYPE entry that never filled and was canceled.

---

## 4. Hyperliquid top-trader study: `hyperliquid_top_traders/`
Tracks public positions/fills of top Hyperliquid leaderboard traders (free public HL API). Addresses are public on-chain addresses.

| file | rows | content |
|---|---|---|
| TRADERS.md | – | 15 selected traders + 35 rejected candidates with reasons |
| REPORT.md | – | early review (2026-12-07 23:48 EST): long/short split, entry outcomes, two pending rules |
| rules_ledger.json | 2 rules | candidate rules from their entries, awaiting out-of-sample data |
| hl_traders_table.csv | 50 | leaderboard candidates examined: address, rank, selected (1/0), reason, account value, PnL/ROI (all-time, month), volume, fills/day, maker share |
| hl_entry_events.csv | 440 | **entry events**: clusters of opening/adding fills (gap > 15 min starts a new cluster, min $2,000 notional) |
| hl_completed_trades.csv | 5 | reconstructed full position lifecycles (few, because whales scale in/out for months) |
| hl_live_position_events.csv | 8 | live-polled position changes (open/add/reduce/close) since the poller started |
| long_short_pnl_split.csv | 15 + total | per-trader realized PnL from their own perp fills, split long vs short, net of fees (funding not included) |

### `hl_entry_events.csv` columns
- `id, trader, coin, direction` (long/short), `t` (entry time, epoch ms) + `entry_time_utc`, `px` (trader's entry price), `notional` (USD), `kind` (`open` = new position, `add` = added to existing), `source` (`backfill` = from historical fills, `live` = caught by the poller).
- `follow_t`, `follow_px` (+ `follow_time_utc`): time/price a copier could have entered.
- Features at entry (stored by the study): `ret_15m/1h/4h/24h` = coin return over the prior window; `funding_hr` = HL hourly funding rate (fraction; + means longs pay shorts); `premium` = HL perp premium vs oracle; `btc_ret_1h/4h/24h` = BTC prior returns; `n_same` / `n_opp` = number of other tracked traders holding the same coin in the same / opposite direction; `vol_24h` = 24h USD volume; `oi` = open interest.
- Outcomes (stored): `fwd1h/fwd4h/fwd24h` = coin return over the next 1/4/24h in the trade's direction; `fund4h` = funding over 4h signed for the position; `net4h` = fwd4h − 2 × 0.045% HL taker fee − fund4h. `quality` = candle interval used (`15m`/`1h`).
- **Recomputed columns `rc_*`** (added for this export): same definitions, recomputed from the latest candle/funding backfill (snapshot ~13:28 UTC Dec 8). They cover 320 entries with a 4h outcome vs 138 stored. Stored values were computed earlier with only 1h candles for BTC, so stored and `rc_` differ slightly where 15m candles now exist. Prefer `rc_*`. Many older entries (2024–mid-2026) have no candle history, so their outcomes are blank.

---

## 5. Edge lab (order flow / liquidations / funding / OI): `edge_lab/`
| file | content |
|---|---|
| REPORT.md | edge-lab report: data sources, coverage, 12 frozen rules, live walk-forward status (all COLLECTING), historical in-sample check |
| rules_ledger.json | the 12 pre-registered rules (S1–S12) with `defined_at`; each rule is scored only on data recorded after that time |
| historical.md / historical.json | in-sample historical check on hourly funding/OI (e.g. very negative funding + rising OI → long) |
| funding_thresholds.json | per-coin funding percentile thresholds |
| results.json | per-rule, per-horizon, per-cost-tier live results |
| rule_events.csv | every rule event so far with forward returns (`g_*` gross, `b_*` baseline), spreads |
| feature_samples/*.csv.gz | recorded collector data for 2026-12-08 12:14–13:32 UTC (~1.3 h; collector started 12:14 UTC), all 16 coins + a market-wide `_ALL` row |

### Data sources collected by the edge-lab collector (all free public feeds, no keys)
- **Coinbase Exchange**: `matches` (every spot trade with taker side) and `level2_batch` book (top 50 levels).
- **Hyperliquid**: `trades`, `bbo`, `l2Book` (~10 s refresh), `activeAssetCtx` (funding, OI, mark, oracle, premium).
- **OKX**: `liquidation-orders` (all swaps), `open-interest`, `funding-rate`.
- **Bybit linear**: `allLiquidation.<coin>`, `tickers` (OI, funding, mark/index). Bybit REST is geo-blocked from our servers; the websocket works.
- Hyperliquid has no public market-wide liquidation feed, so liquidations come from OKX + Bybit only.

### `feature_samples/bars10s_*.csv.gz`: one row per coin per 10 s (7,922 rows; 16 coins + `coin=_ALL`)
- `ts` epoch **seconds** (bar start), `coin`.
- Prefix `cb_` = Coinbase spot, `hl_` = Hyperliquid perp, `bb_` = Bybit linear, `okx_` = OKX swaps.
- Trades: `*_buy_usd` / `*_sell_usd` = taker-buy / taker-sell USD volume in the 10 s (CVD = buy − sell); `*_nb` / `*_ns` = number of buy/sell trades; `*_lg_buy_usd` / `*_lg_sell_usd` = large prints (large = $100k BTC/ETH, $50k SOL/XRP/DOGE/HYPE, $20k others); `*_open/high/low/last` = trade prices in the bar.
- Book (USD): `*_bid`, `*_ask` best prices; `*_bid1_usd`, `*_ask1_usd` size at best level; `*_bid_d10` / `*_ask_d10` depth within 10 bps of mid; `*_bid_d50` / `*_ask_d50` depth within 50 bps. `cb_l2n` = Coinbase book updates in the bar.
- HL context: `hl_mark`, `hl_oracle`, `hl_mid`, `hl_funding` (hourly rate), `hl_oi`, `hl_premium`.
- Bybit: `bb_last`, `bb_mark`, `bb_index`, `bb_oi_usd`, `bb_funding`, `bb_bid`, `bb_ask`, `bb_liq_long_usd`, `bb_liq_short_usd`, `bb_liq_n`.
- OKX: `okx_oi_usd`, `okx_funding`, `okx_liq_long_usd`, `okx_liq_short_usd`, `okx_liq_n`. Liquidation columns in bars: use the `liqs` file for liquidation features (see caveat).
- `coin = _ALL` = market-wide row: sums of liquidation USD (OKX all swaps + Bybit tracked coins) and liquidation counts across coins; used by rule S2.

### `feature_samples/liquidations_*.csv.gz` (686 events)
`ts_ms` exchange time, `recv_ms` our receive time, `venue` (okx/bybit), `inst` instrument, `coin`, `liq_side` = side of the **liquidated position** (`long` = a long was liquidated → forced selling), `px`, `qty`, `usd`.

### `feature_samples/px1s_*.csv.gz` (4,642 rows)
One row per second: last mid per coin per venue (`cb_BTC, hl_BTC, bb_BTC, ...`) for lead-lag studies.

Edge-lab cost tiers (round trip): `lab_taker` 0.50% + Coinbase spread; `perp_taker` 0.10% + HL spread; `maker` 0.04%. Returns on Coinbase spot mid, entry 10 s after the signal bar closes.

---

## 6. Meme copy-wallet study: `meme_wallet_study/`
| file | rows | content |
|---|---|---|
| REPORT.md | – | copy-wallet entry/exit signal review |
| review_latest.json | – | latest review output (2026-12-08 01:31 UTC) |
| rules_ledger.json | – | proposed copy rules (e.g. wait for the 2nd tracked wallet to buy) with in-sample stats |
| meme_tracked_wallets.csv | 140 | tracked Solana wallets with status (include/exclude/flag), source and leaderboard stats (public addresses) |
| meme_wallet_trade_events.csv.gz | 15,685 | every tracked-wallet swap with market features at the time and forward outcomes |

### `meme_wallet_trade_events.csv.gz` columns
- Identity: `swap_rowid`, `signature` (Solana tx signature, public), `wallet`, `token_mint`, `token_symbol`, `side` (buy/sell), `dex`, `pool`, `pair_dex`, `is_transfer` (1 = transfer, not a swap), `is_launch_tx`, `tracker_source`.
- Times (UTC ISO): `block_time` (on-chain), `ingested_ts` (when we stored it), `snapshot_ts`, `feature_ts` (time the market features describe), `recorded_ts`.
- `capture` = `live` or `backfill`. `feature_source` = `dexscreener_live`, `recorder_snapshot`, `tape`, `none`. `feature_age_min` = block_time − feature_ts in minutes (>0 = features precede the swap; <0 = snapshot after it). `lag_sec` = snapshot_ts − block_time.
- Market features: `price_usd`; `pc_m5/h1/h6/h24` price change %; `vol_*` USD volume; `buys_*`/`sells_*` counts; `liquidity_usd`, `fdv_usd`, `mcap_usd`; `pair_created_at`, `pair_age_h`.
- Wallet/social features: `wallet_size_sol`, `size_sol`, `size_usd`, `price_sol`; `tracked_holders_before`, `tracked_buyers_1h_before`, `tracked_sellers_1h_before`, `tracked_buyers_before_distinct`, `wallet_nth_tracked_buyer` (1 = first tracked buyer), `wallet_prior_buys_same_token`.
- Outcomes (fractions): `ref_price_usd`/`ref_source`; `base_price_usd` = copier-style base (first tape/candle price at/after the feature-visible time), `base_delay_sec`; `fwd_{1h,6h,24h}_max_gain / _max_dd / _end_ret` and `done_*` flags; `wallet_exit_ts`, `wallet_exit_ret`; `follow_exit_ts`, `follow_ret_gross`, `follow_ret_net` (gross − **15% round-trip cost**), `follow_done`; `n_points_24h`, `path_source`, `labeled_ts`, `copy_available_ts`, `copy_status` (`missed_wallet_sold_before_copy`, `wallet_exit`, `time_cap_24h`).

---

## Known caveats (please read)
1. **Alpaca crypto bars include quote midpoints and ask-side spikes.** Alpaca's historical crypto bars mix in the quote midpoint; on thin books a momentary ask spike creates a high wick that a seller could never fill. Backtests scored on Alpaca bars (e.g. SUMMARY.md champion PF 1.42) are inflated. On sellable prices the champion's OOS PF is ~0.58. The lab now judges on **Coinbase trade-built bars** plus **live bid/ask tape fills**.
2. **Tape entries and exits fill at bid/ask** (buy at ask, sell at bid; shorts sell at bid, cover at ask), including the 0.25% taker fee. When no fresh quote existed (< 30 s), a modeled mid ± slippage was used and `degraded_fill` = true.
3. **Shorts are paper-only.** Alpaca spot doesn't allow shorting; shorts are simulated on Coinbase coins with perp funding **modeled** (Hyperliquid hourly funding where listed, else −0.001%/h).
4. **Small samples everywhere.** The tape has ~16 h of data and 656 closed trades spread over 80 correlated variants. Live edge-lab rules are all still COLLECTING (0–2 events). The HL study has 440 entries but only 320 with a 4h outcome. The meme review has ~115 copier follow results. Treat all patterns as hypotheses.
5. **Correlated rows:** tape variants overlap on the same coin/time; HL entries cluster by trader and coin; edge-lab events can overlap in time. Use distinct-time/day grouping when testing significance.
6. **Edge-lab liquidations:** before 2026-12-08 12:23 UTC, OKX inverse swaps (`*-USD-SWAP`) had `usd` = qty × px (too big by × px); the study recomputes those as `usd` = qty from the `liqs` file.
7. HL long/short split is from the traders' own fills, net of fees, **funding not included**. One whale's BTC longs dominate the long total.
