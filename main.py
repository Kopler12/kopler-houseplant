"""The Houseplant's Complaint, One Line.

make.fun competition entry: u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb

Writes a single text message -- what a thirsty houseplant would text its
owner after a week without water -- to /output/entry.txt.

Self-contained, no network, no input files. The line is a single string
constant, written with no trailing newline so the file holds exactly one
line within the 1-140 character gate.
"""

import os

LINE = "You posted seven times this week and I still haven't had a drink. My leaves are keeping receipts."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
