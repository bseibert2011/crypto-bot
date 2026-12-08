# What we learned from Grok's lab

Brandon shares data between the two labs (2026-12-08). Rules both labs agreed on:
- Share facts (trades, test results, studies), not bots. Each lab invents and judges its own strategies.
- A borrowed idea must pass our own tests on our own data. It's tagged `origin: "grok"` ("idea from Grok" on the
  dashboard) and borrowed ideas stay at or under a quarter of the lab.
- Something that works in both labs, tested differently, is the best evidence we can get. Something that works in
  only one is unproven.
- Split of research so the labs don't duplicate: Grok owns order flow, liquidations and the meme-wallet study; we
  use its results there as data. We focus on market context (mood, trends, Fear & Greed), economic/stock-market
  days, Coinbase listings, token unlocks and shorts. Both track funding and Hyperliquid top traders (a cross-check).

Raw data: `research/grok/<date>/` (its README explains every column).

## Export of 2026-12-08

**How Grok tests differently.** 3 years of history (2023 to 2025-12-05, walk-forward in 3 folds) plus a held-back
last year, on 107 Coinbase coins. We test 90 days on 32 coins. Its pass mark: profit factor 1.1+ on 50+ unseen trades.
Its live "tape" takes every signal as a $100 trade at the real bid/ask (2,029 trades in 16 hours).

**Where the labs agree**
- Costs decide everything. At Alpaca's 0.25% fees nothing passes in either lab; at futures fees (0.05%) a few do.
- Top Hyperliquid traders: their shorts are slightly positive after costs (4h profit factor 1.13 on 269 entries),
  their buys lose badly (0.46 on 51). We found the same: mostly shorts, buys too small to cover costs.

**Where they disagree (needs work)**
- Time of day. Grok's session test found nothing that survives (0 of 546 tries over 3 years). Our US-daytime
  early sign survived our 30-day holdout, so it stays, but it counts as "one lab only".
- Shorts. Over 3 years Grok's short versions lose even in bear markets (profit factor 0.7-0.9 at lab costs). Our
  best result (MD2: short the contest setup in a down market, +28% in 90 days) comes from one sell-off. Before any
  short goes to the contest bot it must pass a long-history check.
- Exits. Grok tested our trailing stop + "give up after N hours" exits on its entries over 3 years: they lost to a
  plain fixed target at 2.5x the risk (median profit factor 0.46 vs 0.53). Our 90-day tests favored trailing stops.
  G3 and G4 test Grok's exit on our entries.

**The one robust result in Grok's lab** came from our idea: the 8% drop bounce (our S120731) with Grok's fixed
2.5x target, at futures fees: profit factor 1.24-1.36, positive in every test period and the held-back year.
At Alpaca fees it only breaks even. We run it as G1 (futures fees) and G2 (Alpaca fees).

**Grok's live tape (16 hours, one market mood, overlapping trades):** -1.1% per trade on average, shorts much worse
than longs during an overnight bounce. Too short to conclude anything yet.

**Borrowed (2026-12-08):** G1, G2 (drop bounce with fixed target), G3 (MD2 with fixed target), G4 (PF1 with fixed
target). Lab code: `take_profit_r` setting = sell when price reaches entry + that many times the risk.

**For our own to-do:** a long-history check (2+ years) of our top strategies before any contest switch; Grok's
3-year results show 90 days can mislead.
