# The idea pipeline

Every idea that fails gets reviewed and retested before it is given up on (Brandon, 2026-12-10; bot/lab/pipeline.py). Fixes are set before testing and run in the next daily 90-day test (the quick test: 20+ trades, profit factor 1.1+, money made in both halves). A fix that passes joins the lab and goes on to the 2-year check, the deep check since 2020 and live paper trading. Enough is enough: shelved after 3 rounds of up to 5 fixes with none passing, or at once when no version shows any direction before costs. The idea rescuer (AI agent) adds its own fixes through lab/pipeline/suggestions.json and can reopen a shelved idea once.

Reviewing 22 · promoted 9 · shelved 0 · live only 6

## Being reviewed

| Idea | What went wrong | Round | Fixes tried (90-day result) | Verdict |
|---|---|---|---|---|
| S120820. Short: Momentum +2.9% in 5 candles · 15m | exits or costs | 1 | only the 11 biggest coins (+0.7%); give up after 12 hours unless up 1% (-15.6%); the exit its own trades liked best (target 3R) (-7.2%); sell at 2x the risk (fixed target) (-17.1%); let winners run (trailing stop) (-15.2%) |  |
| TD1. Daily trend: new 20-day high | no edge | 1 | trade not in a downtrend (+0.2%); trade only in an uptrend (+0.2%); trade only in a downtrend (+0.0%); trade only in a flat market (-3.6%); bet the other way (already tested); the exit its own trades liked best (target 3R) (-2.5%) |  |
| FG2. Short: extreme greed (Fear & Greed over 80) | unknown | 1 | read 1-hour candles (+0.0%); read 4-hour candles (+0.0%); trade not in a downtrend (+0.0%); trade only in an uptrend (+0.0%); trade only in a downtrend (+0.0%) |  |
| G1. Grok: bounce after an 8% drop, 2.5x target, futures fees | unknown | 1 | read 1-hour candles (-6.6%); read 4-hour candles (-14.9%); trade not in a downtrend (+1.5%); trade only in an uptrend (+4.9%); trade only in a downtrend (-8.9%) |  |
| RS121103. Momentum +2.7% in 2 candles · 5m · stop to breakeven after + | unknown | 1 | trade not in a downtrend (+1.9%); trade only in an uptrend (+8.1%); trade only in a downtrend (-8.5%); trade only in a flat market (-8.7%); bet the other way (+13.1%) |  |
| Q. Momentum burst | exits or costs | 1 | the exit its own trades liked best (target 1R, stop x2) (-9.1%); sell at 2x the risk (fixed target) (+10.8%); let winners run (trailing stop) (+7.9%); read 1-hour candles (-6.6%); read 4-hour candles (-17.7%) |  |
| L2. Volume spike +2.0% on 5.0x volume · 5m · limit buys lower | exits or costs | 1 | the exit its own trades liked best (hold 4h, stop x2) (+10.2%); sell at 2x the risk (fixed target) (+9.3%); let winners run (trailing stop) (+16.2%); read 1-hour candles (+7.5%); read 4-hour candles (+4.4%) |  |
| X120804. Short: early signs of a drop: S&P 500 over the last hour (ma | exits or costs | 1 | the exit its own trades liked best (target 1.5R, stop x1.5) (+15.0%); sell at 2x the risk (fixed target) (+26.6%); let winners run (trailing stop) (+21.2%); wider stop (x1.5) (+15.7%); limit buys (cheaper, may not fill) (+17.2%) |  |
| S120823. Bounce after a 7% drop · 5m | exits or costs | 1 | the exit its own trades liked best (hold 24h, stop x2) (+15.9%); sell at 2x the risk (fixed target) (+19.9%); let winners run (trailing stop) (+15.9%); read 1-hour candles (-7.6%); read 4-hour candles (-2.4%) |  |
| T120801. Volume spike (5x), futures fees · up/chop market only · loos | exits or costs | 0 | — |  |
| SK3. Short: stocks falling, coin turning down | unknown | 0 | — |  |
| S120720. Volume spike +2.4% on 3.2x volume · 5m | exits or costs | 0 | — |  |
| S120734. Momentum +2.7% in 2 candles · 5m | exits or costs | 0 | — |  |
| R120801. Volume spike (5x), futures fees · up/chop market only | exits or costs | 0 | — |  |
| R120803. Grok exit on volume spike (futures fees), 2.5x target · up/c | exits or costs | 0 | — |  |
| X120801. Short: early signs of a drop: S&P 500 over the last hour (ma | exits or costs | 0 | — |  |
| N120804. Short: early signs of a drop: S&P 500 over the last hour (ma | exits or costs | 0 | — |  |
| E. Looser breakout, every 5 min | exits or costs | 2 | the exit its own trades liked best (target 3R, stop x2) (+12.9%); sell at 2x the risk (fixed target) (+1.2%); let winners run (trailing stop) (+3.1%); read 1-hour candles (+1.8%); read 4-hour candles (-20.9%); wider stop (x1.5) (-7.3%); limit buys (cheaper, may not fill) (-8.4%); trade not in a downtrend (+16.2%); trade only in an uptrend (+25.1%); trade only in a downtrend (-28.3%) |  |
| K. Current entries, wide exits | exits or costs | 2 | the exit its own trades liked best (hold 24h, stop x1.5) (-10.6%); sell at 2x the risk (fixed target) (-19.0%); let winners run (trailing stop) (-1.9%); read 1-hour candles (-3.1%); read 4-hour candles (-21.4%); wider stop (x1.5) (-0.6%); limit buys (cheaper, may not fill) (+0.7%); trade not in a downtrend (+24.7%); trade only in an uptrend (+32.3%); trade only in a downtrend (-35.6%) |  |
| L. Current bot, only when Bitcoin is trending up | exits or costs | 2 | the exit its own trades liked best (hold 24h, stop x1.5) (-5.1%); sell at 2x the risk (fixed target) (-1.7%); let winners run (trailing stop) (-16.4%); read 1-hour candles (-14.8%); read 4-hour candles (-26.8%); wider stop (x1.5) (+1.6%); limit buys (cheaper, may not fill) (-6.4%); trade not in a downtrend (+11.8%); trade only in an uptrend (+20.3%); trade only in a downtrend (-10.7%) |  |
| LB. Contest bot rules, limit buys 0.5% lower | exits or costs | 2 | the exit its own trades liked best (target 3R, stop x2) (-14.2%); sell at 2x the risk (fixed target) (-18.0%); let winners run (trailing stop) (+15.3%); read 1-hour candles (+4.1%); read 4-hour candles (-7.2%); wider stop (x1.5) (+7.9%); limit buys (cheaper, may not fill) (already tested); trade not in a downtrend (+30.6%); trade only in an uptrend (+36.7%); trade only in a downtrend (-33.3%); trade only in a flat market (-12.0%) |  |
| B. Current bot, looks every 5 min | unknown | 2 | read 1-hour candles (-7.7%); read 4-hour candles (-20.0%); trade not in a downtrend (+13.6%); trade only in an uptrend (+22.3%); trade only in a downtrend (-37.4%); trade only in a flat market (-16.7%); bet the other way (-15.6%); sell at 2x the risk (fixed target) (-2.0%); let winners run (trailing stop) (+9.7%); wider stop (x1.5) (-20.0%) |  |

## Passed the quick test (on to the 2-year check)

| Idea | What went wrong | Round | Fixes tried (90-day result) | Verdict |
|---|---|---|---|---|
| LA. Contest bot rules, limit buys | no edge | 1 | read 1-hour candles (-5.0%); read 4-hour candles (-20.6%); trade not in a downtrend (+30.3%); trade only in an uptrend (+35.6%); trade only in a downtrend (-41.0%) | fix 'trade only in an uptrend' passed the quick test |
| MD2. Short: contest rules upside down, down market only | exits or costs | 1 | stop to breakeven after +1R (-1.8%); only the 11 biggest coins (+12.4%); the exit its own trades liked best (target 3R, stop x2) (-8.5%); sell at 2x the risk (fixed target) (+6.8%); let winners run (trailing stop) (+12.6%) | fix 'only the 11 biggest coins' passed the quick test |
| S121124. Short: Daily trend: new 20-day high · 15m | exits or costs | 1 | room for 3 trades at once (+9.0%); the exit its own trades liked best (target 3R) (+16.5%); sell at 2x the risk (fixed target) (+16.1%); let winners run (trailing stop) (+17.4%); wider stop (x1.5) (+22.4%) | fix 'room for 3 trades at once' passed the quick test |
| T120703. Volume spike +2.0% on 5.0x volume · 5m · limit buys · looser | exits or costs | 1 | the exit its own trades liked best (hold 12h) (+9.8%); sell at 2x the risk (fixed target) (+2.0%); let winners run (trailing stop) (+18.2%); read 1-hour candles (-3.2%); read 4-hour candles (+1.8%) | fix 'let winners run (trailing stop)' passed the quick test |
| N120802. Short: early signs of a drop: S&P 500 over the last hour (ma | exits or costs | 1 | the exit its own trades liked best (target 1R, stop x2) (+30.0%); sell at 2x the risk (fixed target) (+21.9%); let winners run (trailing stop) (+18.7%); wider stop (x1.5) (+8.9%); limit buys (cheaper, may not fill) (+11.0%) | fix 'the exit its own trades liked best (target 1R, stop x2)' passed the quick test |
| S120834. Volume spike +2.1% on 4.8x volume, Bitcoin-up only · 15m | wrong side | 1 | bet the other way (+2.9%); bet the other way, read 1-hour candles (-13.6%); bet the other way, read 4-hour candles (+7.4%); bet the other way, the exit its own trades liked best (hold 12h) (-0.0%); bet the other way, sell at 2x the risk (fixed target) (+0.1%) | fix 'bet the other way, read 4-hour candles' passed the quick test |
| G3. Grok exit on our best short: down market, 2.5x target | exits or costs | 1 | the exit its own trades liked best (target 3R, stop x2) (-7.0%); sell at 2x the risk (fixed target) (already tested); let winners run (trailing stop) (already tested); read 1-hour candles (+4.4%); read 4-hour candles (+3.5%); wider stop (x1.5) (+10.5%); limit buys (cheaper, may not fill) (+13.3%) | fix 'read 4-hour candles' passed the quick test |
| G4. Grok exit on volume spike (futures fees), 2.5x target | exits or costs | 1 | the exit its own trades liked best (hold 12h) (+2.6%); sell at 2x the risk (fixed target) (-0.6%); let winners run (trailing stop) (+15.2%); read 1-hour candles (+4.0%); read 4-hour candles (+10.4%) | fix 'let winners run (trailing stop)' passed the quick test |
| S120708. Volume spike +2.0% on 5.0x volume · 5m | exits or costs | 1 | the exit its own trades liked best (hold 4h) (+7.1%); sell at 2x the risk (fixed target) (-0.6%); let winners run (trailing stop) (+15.2%); read 1-hour candles (+1.0%); read 4-hour candles (+4.7%) | fix 'let winners run (trailing stop)' passed the quick test |

## Shelved (enough is enough)

| Idea | What went wrong | Round | Fixes tried (90-day result) | Verdict |
|---|---|---|---|---|

## Live only (no past-price test can replay it; judged by live trading)

| Idea | What went wrong | Round | Fixes tried (90-day result) | Verdict |
|---|---|---|---|---|
| SM1. Follow top traders: any one buys $25k+ | unknown | 1 | trade not in a downtrend (can't be tested on past prices); trade only in an uptrend (can't be tested on past prices); trade only in a downtrend (can't be tested on past prices); trade only in a flat market (can't be tested on past prices); bet the other way (already tested); sell at 2x the risk (fixed target) (can't be tested on past prices) | no past-price test can replay it (live trader feeds or 1-minute looks); only live trading can judge it |
| SM2. Follow top traders: 2+ agree within an hour | unknown | 0 | — | no past-price test can replay it (live trader feeds or 1-minute looks); only live trading can judge it |
| SM3. Follow top traders, limit buys | unknown | 0 | — | no past-price test can replay it (live trader feeds or 1-minute looks); only live trading can judge it |
| SM4. Follow top traders: big buys only, quick exits | unknown | 0 | — | no past-price test can replay it (live trader feeds or 1-minute looks); only live trading can judge it |
| SF. Short when top traders short | unknown | 0 | — | no past-price test can replay it (live trader feeds or 1-minute looks); only live trading can judge it |
| C. Current bot, looks every 1 min | unknown | 1 | read 1-hour candles (can't be tested on past prices); read 4-hour candles (can't be tested on past prices); trade not in a downtrend (can't be tested on past prices); trade only in an uptrend (can't be tested on past prices); trade only in a downtrend (can't be tested on past prices) | no past-price test can replay it (live trader feeds or 1-minute looks); only live trading can judge it |
