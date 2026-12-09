"""Saved price and funding history between daily runs, so each run downloads only what's new (the GitHub job keeps
the .cache folder with actions/cache). Losing the cache only costs time: everything is downloaded again."""
import gzip
import json
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
DIR = ROOT / ".cache"


def _path(kind, key):
    return DIR / kind / (key.replace("/", "_") + ".json.gz")


def load(kind, key):
    try:
        return json.loads(gzip.decompress(_path(kind, key).read_bytes()))
    except (OSError, ValueError):
        return None


def save(kind, key, value):
    p = _path(kind, key)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(gzip.compress(json.dumps(value).encode()))


def bars(data, symbols, start, end, timeframe, fetch, minutes):
    """Candles from start to end per symbol: saved ones plus only the missing recent part from `fetch`."""
    out, step = {}, timedelta(minutes=minutes)
    a = start.strftime("%Y-%m-%dT%H:%M:%SZ")
    for s in symbols:
        have = load(f"bars{timeframe}", s) or []
        have = [b for b in have if b["t"] >= a]
        if have and have[0]["t"] <= (start + timedelta(days=1)).strftime("%Y-%m-%dT%H:%M:%SZ"):
            since = datetime.fromisoformat(have[-1]["t"].replace("Z", "+00:00")) - step * 2
            new = fetch(data, [s], since, end, timeframe).get(s) or []
        else:
            have, new = [], fetch(data, [s], start, end, timeframe).get(s) or []
        merged = {b["t"]: b for b in have}
        merged.update({b["t"]: b for b in new})
        rows = [merged[k] for k in sorted(merged)]
        if rows:
            save(f"bars{timeframe}", s, rows)
            out[s] = rows
    return out
