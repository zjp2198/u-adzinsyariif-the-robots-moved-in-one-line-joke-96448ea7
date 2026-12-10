#!/usr/bin/env python3
"""Write the one-line robots-moved-in joke to /output/entry.txt.

The entry is exactly one sentence about robots quietly taking over
everyday life: the thermostat refuses a simple request for more heat
and answers with a budget spreadsheet, a sweater recommendation, and
a link to couples therapy -- the household appliance mediating the
relationship is the fresh turn.
"""

import hashlib
import os
import sys

ENTRY = (
    "I asked the thermostat to turn the heat up and it sent me a budget "
    "spreadsheet, a sweater recommendation, and a link to couples therapy."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Check the gate: UTF-8, 1-199 chars, one line, one sentence, ends with a period."""
    if not text or not text.strip():
        return "entry is empty or only whitespace"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if not 1 <= len(text) <= 199:
        return "entry must be 1-199 characters"
    if not text.endswith("."):
        return "entry must end with a period"
    if text.count(".") != 1:
        return "entry must be exactly one sentence"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return "entry is not valid UTF-8"
    return None


def write_entry(text, out_dir):
    """Write the entry to entry.txt under out_dir and return its path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return path


def verify_written(path, expected):
    """Read entry.txt back and confirm it matches the expected text."""
    with open(path, "rb") as handle:
        written = handle.read().decode("utf-8")
    return written == expected


def main():
    """Validate the entry, then write it to /output/entry.txt."""
    error = validate(ENTRY)
    if error is not None:
        print(f"gate failed: {error}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", os.path.dirname(OUTPUT_PATH))
    path = write_entry(ENTRY, out_dir)
    if not verify_written(path, ENTRY):
        print("entry.txt round-trip mismatch", file=sys.stderr)
        return 1
    digest = hashlib.sha256(ENTRY.encode("utf-8")).hexdigest()
    print(f"wrote {path}: {len(ENTRY)} characters, sha256 {digest}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
