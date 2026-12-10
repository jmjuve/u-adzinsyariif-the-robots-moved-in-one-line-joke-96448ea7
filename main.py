#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest.

Writes one single-line joke about robots quietly taking over everyday
life to /output/entry.txt.

Gate (per the competition rules): entry.txt must be UTF-8 text of
1-240 characters, not only white space, and the joke itself is one line.
"""

import os

ENTRY = (
    "My kettle gives me a performance review every morning now — "
    "my tea is 'adequate', but my pouring, apparently, 'lacks ambition'."
)


def main():
    # Self-check the gate before writing.
    assert 1 <= len(ENTRY) <= 240, "entry must be 1-240 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
