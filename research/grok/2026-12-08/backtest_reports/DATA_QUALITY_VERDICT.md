# Data-quality verdict: Alpaca bars vs what our bot can actually trade (Dec 7, 2026)

Box-only, read-only diagnostics in `research/dataquality/` (Alpaca market-data REST only, paper account, no orders).
Follows up `DATA_CHECK_ALPACA_VS_COINBASE.md` (champion 1h: Alpaca bars PF 1.20 vs Coinbase 0.64 on the same 24 coins and fees).

## Verdict (plain words)
**The champion's backtest edge on Alpaca bars is inflated.** It is not a Coinbase-vs-Alpaca market difference; it is how Alpaca builds its crypto bars.
Alpaca's bars mix in the **quote midpoint**, and on Alpaca's thin crypto exchange the ask sometimes jumps far above the bid for a moment.
The midpoint then spikes, the bar gets a high wick, and the backtest counts a take-profit. But a sell only fills at the **bid**, and the bid never went there.
On the price a seller actually gets (Alpaca's bid, which matches Coinbase's trade-built highs), the champion **loses money** in the out-of-sample backtest (PF about 0.58).

So: **do not treat PF 1.42 (all 31 Alpaca coins) or 1.20 (24 overlap coins) as a real edge.** Whether the live squeeze strategy has any edge is now **unknown** and has to be shown by live bid/ask paper results (the tape's Alpaca-venue trades and the live paper bot), not by historical Alpaca bars.

## Evidence

### 1. Alpaca documents it
- Alpaca "Historical Crypto Data" and "Market Data FAQ": *"Crypto bars contain quote mid-prices ... If in a bar no trade happens, the volume will be 0, but the prices will be determined by the quote prices."* Alpaca staff on the forum: *"The midpoint quote otherwise acts as an actual trade when calculating the bar. Because of this, bars can sometimes seem off if the bid/ask spread is very large."*
- Our Alpaca archive agrees: 42% of Alpaca 1h bars on the 24 overlap coins have **zero Alpaca trades** (ONDO 77%, POL 90%, WIF 86%). Today (Dec 7) 1,015 of 1,020 ONDO 1-minute bars and 1,016 of 1,020 BONK 1-minute bars had zero trades.
- Alpaca paper trading (docs "Paper Trading"): orders fill against the **best bid/ask** (a sell fills when its limit is at or below the best bid), not on bar highs.

### 2. Alpaca's historical quotes show the spikes are one-sided asks
64 sampled Alpaca 1h bars whose high was >3% above Coinbase's high (`quote_wick_check.py`, `quote_wick_check.csv`):

| | within 1% of the Alpaca bar high |
|---|---:|
| Highest **bid** in that hour | 1 of 64 |
| Highest Alpaca **trade** | 5 of 44 hours that had trades |
| Coinbase high | 0 of 64 |

Example: UNI 2023-05-25 07:00 UTC, Alpaca bar high 9.979. Quotes at 07:06:37: bid 4.958, **ask 15.00**, mid 9.979. Coinbase high 4.963.
Median gap: the best bid was 15% below the Alpaca bar high.

### 3. Champion take-profit wins checked against the bid
206 sampled champion Alpaca-backtest TP exits; for each, the Alpaca quotes in the hour the Alpaca bar high first touched TP (`tp_touch_bid_check.py`):

| Reached TP in that hour / window | Share |
|---|---:|
| Alpaca mid (what the bar high records) | 100% (206/206) |
| **Alpaca bid (what a sell fills at)** | **64.1% (132/206)** |
| Coinbase high (trade-built) | 64.1% (132/206) |

Bid and Coinbase agreed on every single trade (74 misses on both, 132 hits on both). Where the bid missed, it fell short of TP by a median 7.9%.

### 4. Re-scoring the champion with seller-side prices
Same Alpaca signals and entries; only the high/low the exit logic sees changes (`bid_exit_backtest.py`):

| Exit test | OOS n | OOS PF | Holdout PF |
|---|---:|---:|---:|
| A. Alpaca bar high/low (current backtest) | 1,692 | **1.20** | 0.98 |
| B. Alpaca high minus half the normal spread | 1,692 | 1.19 | 0.92 |
| C. Coinbase high for TP (≈ Alpaca bid) | 1,598 | **0.58** | 0.60 |
| D. Alpaca close for TP | 1,587 | 0.52 | 0.53 |
| E. Coinbase low for stops (downside wicks) | 1,658 | 1.33 | 1.09 |

Normal spreads are not the problem (B ≈ A). The damage is the extreme wicks. Alpaca's extra **downside** wicks cut the other way (E > A), but the upside effect dominates.

### 5. Our live Alpaca paper fills so far (read-only order list)
| Order | Submitted | Filled | Price |
|---|---|---|---|
| ONDO buy limit | 05:29:00 UTC | 05:38:00 UTC | 0.234765 (the limit) |
| HYPE buy limit | 05:29:00 UTC | canceled, never filled | — |
| BONK buy limit | 08:27:26 UTC | 10:56:24 UTC | 0.00000196 (the limit) |
| ONDO stop-limit sell (stop 0.225929, limit 0.219151) | — | **14:30:29 UTC** | **0.2256** (0.15% under the stop) |
| BONK stop-limit sell | resting | — | — |

- The ONDO stop is consistent with both venues: the 14:30 UTC minute low was 0.22510 on Alpaca and 0.22521 on Coinbase. It was a real dip, not a fake wick. One stop-out says nothing about the edge.
- No live take-profit has happened yet, so live TP fills can't be checked yet. BONK is still open, between its stop and TP on Alpaca bars.
- **The tp-watcher triggers TP when the quote *mid* >= TP**, then sells with a limit 0.5% under the bid. So a one-sided ask spike can make the watcher fire a "take-profit" and sell at a bid well below TP. It has not happened yet (0 watcher closes). **Fixed Dec 7, 2026 22:34 UTC (Brandon approved):** TP now fires only on bid >= TP from a usable quote (watcher and cycle). See SERVER.md.

## What the lab should judge strategies on
1. **Primary: live bid/ask fills from the tape and shadow books**, Alpaca venue, after fees. These use real-time Alpaca quotes (buy ask, sell bid) and are the same prices Alpaca paper fills use.
2. **Backtests: score exits on the seller-side price.** Use Coinbase trade-built highs for TP (it matched Alpaca's bid exactly in the sample), or Alpaca historical quotes' bid where available. Keep Alpaca bars only for entries/signals if desired, but report both.
3. **Close the tape's bar-exit hole:** the tape also applies "bar-based safety exits" on closed bars (`on_closed_bar` -> `_bar_exit`), and for the Alpaca venue those bars are Alpaca bars. A wick in an Alpaca bar could close a tape trade at the TP price (booked as `model_price`, flagged degraded). Until fixed, grade Alpaca tape results on quote-driven exits, or exclude degraded exits. Not changed here.
4. Graduation (`GRADUATION.md`) should not count Alpaca-bar backtest PF as evidence.

Caveats: the quote checks sample up to 10 TP exits per coin (206 total) and 64 spike hours; Alpaca's quote history is limited to 10k quotes per request, so only the TP-touch hour was pulled. The direction is consistent across all four checks.
