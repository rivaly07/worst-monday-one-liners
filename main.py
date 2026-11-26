"""Write the worst-Monday one-liner to the judge's output file.

The judge reads exactly one line from /output/entry.txt, so the program
checks the line before writing it: it must fit in 140 characters and it
must not be blank or whitespace only.
"""

import argparse
import os
import sys

LINE = (
    'My worst Monday: I auto-replied "Great question!" to a customer '
    "asking where their data went. It was a great question."
)

MAX_CHARS = 140
DEFAULT_OUT = "/output/entry.txt"


def joke() -> str:
    """The single line the judge scores."""
    return LINE


def check(line: str) -> None:
    """Reject a line that is too long or empty before it reaches the judge."""
    if not line.strip():
        raise SystemExit("entry line is empty or whitespace only")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            f"entry line is {len(line)} chars, limit is {MAX_CHARS}"
        )


def write_entry(path: str, line: str) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


def parse_args(argv=None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Write the one-liner entry.")
    parser.add_argument(
        "--out", default=DEFAULT_OUT, help="output path (default: %(default)s)"
    )
    return parser.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    line = joke()
    check(line)
    write_entry(args.out, line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
