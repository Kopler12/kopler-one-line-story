#!/usr/bin/env python3
"""One Line, One Whole Story - make.fun entry.

Writes a single original one-line flash-fiction story to /output/entry.txt.

The line tells a whole tiny story: Ana, who has rung the chapel bell every
dawn for forty years for a husband who never came home from the war, rings
it once this morning and walks down the hill to marry the baker - the
waiting ends, and the bell that marked her grief marks her release.

Before writing, the program checks the competition gate itself: the text
must be UTF-8, between 1 and 240 characters, and not only whitespace.
"""

import os
import sys

STORY = (
    "Every dawn for forty years, Ana rang the chapel bell for the husband who "
    "never came home from the war; this morning she rang it once, smiled at "
    "the sound, and walked down the hill to marry the baker."
)

MAX_CHARS = 240


def main() -> int:
    text = STORY.strip()
    if not text:
        print("gate failed: the story is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"gate failed: the story is {len(text)} characters, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in text or "\r" in text:
        # The whole point of the contest is one line: a story that spills
        # onto a second line is not the entry this program means to write.
        print("gate failed: the story must fit on a single line", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote /output/entry.txt ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
