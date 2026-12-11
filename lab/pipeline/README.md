# The idea pipeline

Every idea that fails gets reviewed and retested before it is given up on (Brandon, 2026-12-10; bot/lab/pipeline.py). Fixes are set before testing and run in the next daily 90-day test (the quick test: 20+ trades, profit factor 1.1+, money made in both halves). A fix that passes joins the lab and goes on to the 2-year check, the deep check since 2020 and live paper trading. Enough is enough: shelved after 3 rounds of up to 5 fixes with none passing, or at once when no version shows any direction before costs. The idea rescuer (AI agent) adds its own fixes through lab/pipeline/suggestions.json and can reopen a shelved idea once.

Reviewing 18 · promoted 0 · shelved 0

## Being reviewed

| Idea | What went wrong | Round | Fixes tried (90-day result) | Verdict |
|---|---|---|---|---|
| SM1. Follow top traders: any one buys $25k+ | unknown | 1 | trade not in a downtrend (testing); trade only in an uptrend (testing); trade only in a downtrend (testing); trade only in a flat market (testing); bet the other way (already tested); sell at 2x the risk (fixed target) (testing) |  |
| SM2. Follow top traders: 2+ agree within an hour | unknown | 0 | — |  |
| SM3. Follow top traders, limit buys | unknown | 0 | — |  |
| SM4. Follow top traders: big buys only, quick exits | unknown | 0 | — |  |
| LA. Contest bot rules, limit buys | no edge | 0 | — |  |
| S120820. Short: Momentum +2.9% in 5 candles · 15m | exits or costs | 0 | — |  |
| MD2. Short: contest rules upside down, down market only | exits or costs | 0 | — |  |
| TD1. Daily trend: new 20-day high | no edge | 0 | — |  |
| FG2. Short: extreme greed (Fear & Greed over 80) | unknown | 0 | — |  |
| G1. Grok: bounce after an 8% drop, 2.5x target, futures fees | unknown | 0 | — |  |
| RS121103. Momentum +2.7% in 2 candles · 5m · stop to breakeven after + | unknown | 0 | — |  |
| S121124. Short: Daily trend: new 20-day high · 15m | exits or costs | 0 | — |  |
| E. Looser breakout, every 5 min | exits or costs | 2 | the exit its own trades liked best (target 3R, stop x2) (+12.9%); sell at 2x the risk (fixed target) (+1.2%); let winners run (trailing stop) (+3.1%); read 1-hour candles (+1.8%); read 4-hour candles (-20.9%); wider stop (x1.5) (-7.3%); limit buys (cheaper, may not fill) (-8.4%); trade not in a downtrend (+16.2%); trade only in an uptrend (+25.1%); trade only in a downtrend (-28.3%) |  |
| K. Current entries, wide exits | exits or costs | 2 | the exit its own trades liked best (hold 24h, stop x1.5) (-10.6%); sell at 2x the risk (fixed target) (-19.0%); let winners run (trailing stop) (-1.9%); read 1-hour candles (-3.1%); read 4-hour candles (-21.4%); wider stop (x1.5) (-0.6%); limit buys (cheaper, may not fill) (+0.7%); trade not in a downtrend (+24.7%); trade only in an uptrend (+32.3%); trade only in a downtrend (-35.6%) |  |
| L. Current bot, only when Bitcoin is trending up | exits or costs | 2 | the exit its own trades liked best (hold 24h, stop x1.5) (-5.1%); sell at 2x the risk (fixed target) (-1.7%); let winners run (trailing stop) (-16.4%); read 1-hour candles (-14.8%); read 4-hour candles (-26.8%); wider stop (x1.5) (+1.6%); limit buys (cheaper, may not fill) (-6.4%); trade not in a downtrend (+11.8%); trade only in an uptrend (+20.3%); trade only in a downtrend (-10.7%) |  |
| LB. Contest bot rules, limit buys 0.5% lower | exits or costs | 2 | the exit its own trades liked best (target 3R, stop x2) (-14.2%); sell at 2x the risk (fixed target) (-18.0%); let winners run (trailing stop) (+15.3%); read 1-hour candles (+4.1%); read 4-hour candles (-7.2%); wider stop (x1.5) (+7.9%); limit buys (cheaper, may not fill) (already tested); trade not in a downtrend (+30.6%); trade only in an uptrend (+36.7%); trade only in a downtrend (-33.3%); trade only in a flat market (-12.0%) |  |
| B. Current bot, looks every 5 min | unknown | 2 | read 1-hour candles (-7.7%); read 4-hour candles (-20.0%); trade not in a downtrend (+13.6%); trade only in an uptrend (+22.3%); trade only in a downtrend (-37.4%); trade only in a flat market (-16.7%); bet the other way (-15.6%); sell at 2x the risk (fixed target) (-2.0%); let winners run (trailing stop) (+9.7%); wider stop (x1.5) (-20.0%) |  |
| C. Current bot, looks every 1 min | unknown | 1 | read 1-hour candles (testing); read 4-hour candles (testing); trade not in a downtrend (testing); trade only in an uptrend (testing); trade only in a downtrend (testing) |  |

## Passed the quick test (on to the 2-year check)

| Idea | What went wrong | Round | Fixes tried (90-day result) | Verdict |
|---|---|---|---|---|

## Shelved (enough is enough)

| Idea | What went wrong | Round | Fixes tried (90-day result) | Verdict |
|---|---|---|---|---|
