"""Sell ice to a penguin in one line.

Writes the chosen one-line sales pitch to /output/entry.txt
(or $ENTRY_OUTPUT_DIR/entry.txt when set, for local testing).

Deterministic: the exact same bytes are written on every run.
The pitch is a literal string in this file -- no file reads, no network.
"""

import os

LINE = "I know, selling ice to a penguin sounds absurd — but this cube is so clear you can see your own reflection judging you for walking away without it."


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
