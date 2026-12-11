#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse (max 200 chars)."""
import os

ENTRY = (
    "It works on my machine: Tokyo timezone, undocumented FEATURE_X=1, "
    "warm cache; it died at 09:02 when the CEO clicked Pay twice."
)


MAX_CHARS = 200


def main() -> None:
    # Gate self-check: one line, within the character limit.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
