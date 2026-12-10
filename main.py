#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes a short, original letter from the writer to their own future self
about a single crypto lesson worth remembering: the night panic sold half
a SOL position at 2 a.m., and what that night taught.

Usage:
    python3 main.py [--output PATH]

The letter is written to /output/entry.txt by default (the path the
make.fun program/v1 harness grades), UTF-8, one piece of text.
"""

import argparse
import os
import sys

LETTER = (
    "Dear future me,\n"
    "\n"
    "Remember the night you sold half your SOL at 2 a.m. because a "
    "stranger's chart said it was going to zero, then watched it double "
    "by morning while you stared at the ceiling? You didn't lose money "
    "that night. You lost sleep, and trust in your own homework.\n"
    "\n"
    "So here is the deal: before you ever sell in a panic again, sleep "
    "first. The chart will still be there in the morning. So will you.\n"
    "\n"
    "Hold on. — Me"
)

MAX_CHARS = 500


def build_letter() -> str:
    """Return the letter, checked against the bounty gate (1-500 chars)."""
    text = LETTER.strip()
    if not text:
        raise ValueError("letter is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"letter is {len(text)} characters, over the {MAX_CHARS} cap"
        )
    return text


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the letter to your future self."
    )
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="where to write the letter (default: /output/entry.txt)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="only validate the letter (1-500 chars, non-blank) and exit",
    )
    args = parser.parse_args(argv)

    letter = build_letter()
    if args.check:
        print(f"letter OK: {len(letter)} characters, within 1-{MAX_CHARS}")
        return 0
    out_dir = os.path.dirname(os.path.abspath(args.output))
    os.makedirs(out_dir, exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as fh:
        fh.write(letter)
    print(f"wrote {len(letter)} characters to {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
