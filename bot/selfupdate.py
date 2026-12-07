"""Lets the lab and dashboard services pick up new code on their own.

The contest bot's runner pulls the repo from GitHub every 15 minutes. The lab and dashboard notice when any code
file changed since they started and exit; systemd restarts them straight away on the new code. (The contest bot
itself only changes code when Brandon re-runs deploy/setup.sh.)
"""
from pathlib import Path

CODE = Path(__file__).resolve().parent


def fingerprint(root=CODE):
    return tuple(sorted((str(p), p.stat().st_mtime_ns, p.stat().st_size) for p in root.rglob("*.py")))


class Watcher:
    def __init__(self, root=CODE):
        self.root, self.start = root, fingerprint(root)

    def changed(self):
        try:
            return fingerprint(self.root) != self.start
        except OSError:          # a file mid-update: check again next time
            return False
