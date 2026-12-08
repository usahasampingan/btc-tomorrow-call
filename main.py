#!/usr/bin/env python3
"""BTC Tomorrow — revised price call (Round 2 revision).

Deterministic, no external dependencies. Writes the entry sentence
to /output/entry.txt, creating /output if needed.
"""

import os

SENTENCE = "Tomorrow BTC pushes to $48,700 as returning ETF inflows and dip buyers defending $46,500 squeeze shorts out of the weekend washout, with a reclaim of $48,000 confirming the turn. The call is dead on a daily close below $46,500: that breaks the higher low and reopens the $41,000 weekend low."


def main() -> None:
    if not 1 <= len(SENTENCE) <= 400:
        raise ValueError(
            f"entry sentence is {len(SENTENCE)} characters; must be 1-400"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
