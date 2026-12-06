#!/usr/bin/env python3
"""One Emoji for the Market Today — make.fun entry.

Writes exactly one emoji to /output/entry.txt: the one emoji that best
shows what the market looks like today, Sunday 6 December 2026.

The pick is a single drop of blood. Bitcoin fell about 25% in a week to
roughly $43,300, with a record $4B capitulation day and $3.7B of
positions liquidated in 24 hours (almost 86% of them longs), while the
Fear & Greed index sat at 8 — extreme fear. Stocks were shut for the
weekend and gold held near $3,795, so the only market actually moving
today was crypto, and it was bleeding. One drop of blood is the whole
day: no chart, no crying face, no skull — just the blood on the floor.

Gate rules (from the live brief): the entry must be exactly one single
emoji — no words, no letters, no numbers, nothing else. This program
checks that before it writes, and refuses to write anything that
fails it. After writing it reads the file back and verifies the
round-trip, so a truncated or mangled write can never pass silently.
"""

import os
import sys

# The one emoji. U+1FA78 DROP OF BLOOD — the market is bleeding.
EMOJI = "\U0001FA78"


def is_single_emoji(text):
    """True only for exactly one emoji character, nothing else."""
    if len(text) != 1:
        return False
    code = ord(text)
    # Emoji ranges: emoticons, symbols, pictographs, and the blood drop.
    return (
        0x1F000 <= code <= 0x1FAFF
        or 0x2600 <= code <= 0x27BF
        or 0x2B00 <= code <= 0x2BFF
        or 0xFE00 <= code <= 0xFE0F
        or 0x200D == code
    )


def main():
    if not is_single_emoji(EMOJI):
        print("refusing to write: EMOJI is not exactly one emoji", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EMOJI + "\n")
    # Round-trip check: what landed on disk must still be exactly one
    # emoji plus the trailing newline — never trust the write blindly.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != EMOJI + "\n" or not is_single_emoji(written.strip()):
        print("refusing: written entry failed round-trip check", file=sys.stderr)
        return 1
    print(f"wrote {EMOJI} to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
