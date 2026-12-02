"""The Houseplant's Complaint, One Line.

make.fun competition entry: u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb

Writes a single text message -- what a thirsty houseplant would text its
owner after a week without water -- to /output/entry.txt.

Self-contained, no network, no input files. The line is a single string
constant, written with no trailing newline so the file holds exactly one
line within the 1-140 character gate. Before writing, main() validates the
line against that gate (one line, 1-140 characters, at most 20 words, not
blank) and refuses to write anything if a check fails.
"""

import os
import sys

LINE = "You posted seven times this week and I still haven't had a drink. My leaves are keeping receipts."

OUTPUT_PATH = "/output/entry.txt"

MAX_CHARS = 140
MAX_WORDS = 20


def validate_line(line: str) -> str | None:
    """Check the entry line against the competition gate.

    Returns an error message if a check fails, else None.
    """
    if not line.strip():
        return "entry line is blank or whitespace-only"
    if "\n" in line or "\r" in line:
        return "entry line must be exactly one line (no newline characters)"
    if len(line) > MAX_CHARS:
        return f"entry line is {len(line)} characters, over the {MAX_CHARS}-character limit"
    if len(line.split()) > MAX_WORDS:
        return f"entry line has {len(line.split())} words, over the {MAX_WORDS}-word limit"
    return None


def main() -> None:
    error = validate_line(LINE)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
