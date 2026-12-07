# Settings changelog

- 2026-12-07: starting settings (see config/params.json).
- 2026-12-07: added an always-on server runner (bot/live.py, deploy/setup.sh). It runs a cycle 30 seconds after
  each 15-minute bar closes and checks stops every minute, selling at the bid when price hits the stop. While it
  runs (state/live.json less than 40 minutes old), the GitHub run stands aside; otherwise GitHub takes over.
  Strategy settings unchanged. Still paper money.
- 2026-12-07: added a live, read-only dashboard served by the droplet on port 8080 (bot/dashboard.py,
  dashboard/index.html): live price candles with buys, sells, entry and stop lines, open trades, balance over time,
  trade history and the market view. Strategy settings unchanged.
