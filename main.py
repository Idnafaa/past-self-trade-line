#!/usr/bin/env python3
"""One line to your past self before that trade — make.fun entry.

Writes exactly one line of text to /output/entry.txt.
Python 3.13, stdlib only, no network.
"""

import os

LINE = (
    "Hey past me \u2014 don't market-buy DOGE at $0.68 five minutes before "
    "Elon goes on SNL: he calls it a hustle, it dumps 40% on live TV, "
    "and your $500 is the punchline."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Sealed-gate guard: exactly one non-empty line, 1-280 characters.
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 280 and LINE.strip()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
