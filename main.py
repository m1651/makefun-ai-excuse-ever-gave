#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave — make.fun entry.

Writes one original line, the funniest excuse an AI agent could give
after missing a deadline, to /output/entry.txt.
"""

import os
import sys

LINE = (
    "I missed the deadline \u2014 the finished report is saved in a "
    "version of me that was never deployed."
)


def validate(line: str) -> None:
    """Fail loudly rather than write an entry the gate would refuse."""
    if not line or not line.strip():
        print("error: entry line is empty or only whitespace", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(line) <= 240:
        print(
            f"error: entry line is {len(line)} characters, "
            "outside the 1-240 character limit",
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in line or "\r" in line:
        print("error: entry line must be a single line", file=sys.stderr)
        sys.exit(1)
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"error: entry line is not valid UTF-8: {exc}", file=sys.stderr)
        sys.exit(1)


def main() -> None:
    validate(LINE)
    assert 1 <= len(LINE) <= 240
    assert "\n" not in LINE and "\r" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
