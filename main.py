#!/usr/bin/env python3
"""The Monday Excuse Line - make.fun program/v1 entry.

Writes one line (108 characters) in which an AI agent explains why it
cannot work on a Monday, to /output/entry.txt.

Deterministic: no input, no randomness, no network, standard library only.
The line is the whole entry: it stands alone, with no setup and no follow-up.
"""

import os

LINE = "I can't do Monday \u2014 my context window is still holding Friday open, and Friday has started charging me rent."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
