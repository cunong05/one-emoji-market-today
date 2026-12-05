#!/usr/bin/env python3
"""One Emoji for the Market Today — make.fun bounty entry.

Writes exactly one emoji to /output/entry.txt, deterministically, with no
network access and no input. Pure Python 3 standard library.

The pick: 🩸 (U+1FA78 BLOOD DROP)

Why this emoji, for Saturday 5 December 2026:
- Bitcoin flash-crashed to ~$41,500, down ~30% in 45 hours and ~17% in a
  day, its first print below $50,000 since August 2024; its market cap fell
  back under $1 trillion.
- About $4 billion of crypto positions were liquidated in 24 hours, one of
  the largest single-day liquidation events on record; the Crypto Fear &
  Greed Index printed 2/100, a record low.
- Stocks fell with it: Nasdaq -2.4%, S&P 500 -1.5%, Nvidia -8% on a delayed
  10-Q filing, while gold rallied — the classic "blood in the streets" day.
- 🩸 is the deadpan trader's one-word verdict on exactly that day: a
  bloodbath. It beats the generic chart emoji (📉 could be any down day)
  because it names the carnage, and it beats a fear face (😱) because it is
  sharper and funnier at a glance — no caption needed to get the joke.
"""

import os

# The single emoji that captures the market today: a bloodbath.
EMOJI = "\U0001FA78"  # 🩸 BLOOD DROP

OUTPUT_PATH = "/output/entry.txt"
FALLBACK_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "output", "entry.txt")


def write_entry(path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)


def main() -> None:
    try:
        write_entry(OUTPUT_PATH)
    except OSError:
        # Sandbox without a writable /output: keep the entry beside the code.
        write_entry(FALLBACK_PATH)


if __name__ == "__main__":
    main()
