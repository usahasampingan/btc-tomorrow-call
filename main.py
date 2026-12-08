#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes one two-sentence BTC call for tomorrow (Dec 9, 2026) to
/output/entry.txt: direction, single key catalyst, exact invalidation level.
Deterministic: same bytes on every run, no network, no randomness.
"""

import os

ENTRY = (
    "Tomorrow BTC climbs toward $50,000 as the weekend washout to $40,892 "
    "flushes out weak hands and the snapback from $46,491 toward $47,800, "
    "after a brutal 18% week and a 4% day off the lows, shows dip buyers "
    "and short covering still driving the tape. "
    "The call is dead on a daily close below $46,000: that would prove the "
    "bounce was only a dead-cat rally and reopen the Saturday low."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
