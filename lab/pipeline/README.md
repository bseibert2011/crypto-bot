# The idea pipeline

Every idea that fails gets reviewed and retested before it is given up on (Brandon, 2026-12-10; bot/lab/pipeline.py). Fixes are set before testing and run in the next daily 90-day test (the quick test: 20+ trades, profit factor 1.1+, money made in both halves). A fix that passes joins the lab and goes on to the 2-year check, the deep check since 2020 and live paper trading. Enough is enough: shelved after 3 rounds of up to 5 fixes with none passing, or at once when no version shows any direction before costs. The idea rescuer (AI agent) adds its own fixes through lab/pipeline/suggestions.json and can reopen a shelved idea once.

Reviewing 12 · promoted 0 · shelved 0

## Being reviewed

| Idea | What went wrong | Round | Fixes tried (90-day result) | Verdict |
|---|---|---|---|---|
| SM1. Follow top traders: any one buys $25k+ | unknown | 0 | — |  |
| SM2. Follow top traders: 2+ agree within an hour | unknown | 0 | — |  |
| SM3. Follow top traders, limit buys | unknown | 0 | — |  |
| SM4. Follow top traders: big buys only, quick exits | unknown | 0 | — |  |
| SC. Short: volume dump | no edge | 0 | — |  |
| S120820. Short: Momentum +2.9% in 5 candles · 15m | exits or costs | 0 | — |  |
| E. Looser breakout, every 5 min | exits or costs | 1 | the exit its own trades liked best (target 3R, stop x2) (+12.3%); sell at 2x the risk (fixed target) (+3.9%); let winners run (trailing stop) (+1.9%); read 1-hour candles (-0.5%); read 4-hour candles (-21.6%) |  |
| K. Current entries, wide exits | exits or costs | 1 | the exit its own trades liked best (hold 24h, stop x1.5) (-11.1%); sell at 2x the risk (fixed target) (-15.4%); let winners run (trailing stop) (-1.5%); read 1-hour candles (-3.5%); read 4-hour candles (-21.4%) |  |
| L. Current bot, only when Bitcoin is trending up | exits or costs | 1 | the exit its own trades liked best (hold 24h, stop x1.5) (-6.1%); sell at 2x the risk (fixed target) (-2.5%); let winners run (trailing stop) (-4.2%); read 1-hour candles (-15.0%); read 4-hour candles (-26.6%) |  |
| LB. Contest bot rules, limit buys 0.5% lower | exits or costs | 1 | the exit its own trades liked best (target 3R, stop x2) (-14.2%); sell at 2x the risk (fixed target) (-17.9%); let winners run (trailing stop) (+12.1%); read 1-hour candles (+4.2%); read 4-hour candles (-6.9%) |  |
| B. Current bot, looks every 5 min | unknown | 1 | read 1-hour candles (-7.1%); read 4-hour candles (-19.8%); trade not in a downtrend (+17.3%); trade only in an uptrend (+26.9%); trade only in a downtrend (-37.6%) |  |
| C. Current bot, looks every 1 min | unknown | 1 | read 1-hour candles (testing); read 4-hour candles (testing); trade not in a downtrend (testing); trade only in an uptrend (testing); trade only in a downtrend (testing) |  |

## Passed the quick test (on to the 2-year check)

| Idea | What went wrong | Round | Fixes tried (90-day result) | Verdict |
|---|---|---|---|---|

## Shelved (enough is enough)

| Idea | What went wrong | Round | Fixes tried (90-day result) | Verdict |
|---|---|---|---|---|
