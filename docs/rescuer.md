# The idea rescuer

Brandon (2026-12-10): "Every time an idea doesn't work I want an agent to look it over to try and figure out how to
make it work, then we retest that idea. I'm relying on you to catch these things." This is that agent's job.

## What it works on

`lab/pipeline/ideas.json` (written by the daily lab job, bot/lab/pipeline.py; README.md is the readable version):
every failed idea with its diagnosis ("wrong side", "exits or costs", "no edge"), the before-costs move vs random
entries, and every fix already tried with its 90-day result. Also read the idea's strategy in `lab/strategies.json`,
the 90-day details in `lab/backtest/results.json` (entries, exits, "sold too early", market moods, hours, coins), the
2-year and deep checks (`lab/longcheck/`, `lab/deepcheck/`, bull/bear/sideways tables), `lab/levelgrid/` and
`docs/grok-findings.md`.

## What it does each run

For each idea still being reviewed (and any shelved in the last 7 days), ask WHY it fails and what a trader would
change, then write up to 3 fixes per idea, each a concrete change to the strategy's settings, decided before any test:

- think beyond the daily job's own menu (other side, 1-hour/4-hour charts, fixed target vs trailing stop, wider stop,
  limit buys, market-state gates, and combinations of the best two): coins (only majors, only small coins, leave out
  the coins it loses on), time of day or day of week, a confirmation candle, waiting for a pullback, a volume
  condition, a bigger chart for the setup with the smaller one for the entry (lvl_chart / chart), holding longer,
  scaling the stop to the coin's own swings, only after a big market move, etc.
- use only settings the lab supports (config/params.json and EXTRA_SETTINGS in bot/lab/variants.py). An idea that
  needs new code goes into `lab/panel/ideas.json` for the idea panel instead, with the reason.
- never use information from the future, and never tune to the 90-day numbers you are looking at: a fix must have a
  reason a trader would give before seeing the result.
- a shelved idea can be reopened once, with a kind of fix not tried before.

Write the fixes to `lab/pipeline/suggestions.json` (only this file in lab/pipeline; the daily job owns the rest):

```json
{"suggestions": [
  {"id": "R261211-01", "root": "S120804", "what": "only BTC, ETH and SOL", "why": "it loses on small coins, where the
   bounce is swamped by slippage", "set": {"coins": ["BTC/USD", "ETH/USD", "SOL/USD"]}, "at": "2026-12-11"}
]}
```

`id` must be new (R + date + number). `set` holds only the changes (null removes a setting). The next daily lab job
tests them first, ahead of its own menu, in the 90-day quick test; a fix that passes joins the lab and goes on to the
2-year check, the deep check and live paper trading.

## The give-up rule (enough is enough)

An idea is shelved after 3 rounds of up to 5 fixes with none passing the quick test (20+ trades, profit factor 1.1+,
money made in both halves of 90 days), or at once when every version moves like random entries before costs, either
side, on any chart: then there is no direction to fix. The rescuer may reopen a shelved idea once.

## Report

End with 3-5 plain-English lines for Brandon: which ideas you looked at, the most interesting fix and why, anything
promoted or shelved since yesterday. Brandon isn't a trader or programmer: no jargon, numbers first.
