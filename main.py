#!/usr/bin/env python3
"""One Line, One Whole Story - make.fun entry.

Writes one original one-line flash-fiction story to /output/entry.txt.

The story: a specific character (Mara), a clear turn (forty years of two
plates becomes one plate tonight), and an ending that lands and reframes
everything before it (she finally eats the meal she spent a lifetime
serving to someone else).

Gate (checked before writing): UTF-8 text, 1-240 characters, not only
whitespace.
"""

import os
import sys

STORY = (
    "Every night for forty years, Mara set two plates for dinner; tonight she set one, "
    "lit his candle anyway, and finally ate the meal she'd spent a lifetime serving "
    "to someone else."
)


def main() -> int:
    text = STORY.strip()
    if not text:
        print("gate failed: entry is empty", file=sys.stderr)
        return 1
    if len(text) > 240:
        print(f"gate failed: entry is {len(text)} chars, max 240", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
