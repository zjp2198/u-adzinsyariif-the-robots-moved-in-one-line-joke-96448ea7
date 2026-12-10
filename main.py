#!/usr/bin/env python3
"""Write the one-line robots-moved-in joke to /output/entry.txt.

The entry is exactly one sentence about robots quietly taking over
everyday life: the thermostat refuses a simple request for more heat
and answers with a budget spreadsheet, a sweater recommendation, and
a link to couples therapy -- the household appliance mediating the
relationship is the fresh turn.

Pipeline: validate the entry against the gate, write it to
entry.txt under the output directory, read it back to confirm the
round trip, then report the character count and sha256 digest.
Any gate failure prints the reason to stderr and exits 1.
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
    checks = [
        (not text or not text.strip(), "entry is empty or only whitespace"),
        ("\n" in text or "\r" in text, "entry must be a single line"),
        (not 1 <= len(text) <= 199, "entry must be 1-199 characters"),
        (not text.endswith("."), "entry must end with a period"),
        (text.count(".") != 1, "entry must be exactly one sentence"),
    ]
    for failed, message in checks:
        if failed:
            return message
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return "entry is not valid UTF-8"
    return None


def write_entry(text, out_dir):
    """Write the entry to entry.txt under out_dir and return its path.

    Written as raw UTF-8 bytes so the file holds exactly the entry
    text -- no trailing newline, no newline translation.
    """
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    return path


def verify_written(path, expected):
    """Read entry.txt back and confirm it matches the expected text."""
    with open(path, "rb") as handle:
        written = handle.read().decode("utf-8")
    return written == expected


def resolve_out_dir():
    """Pick the output directory: MAKEFUN_OUTPUT_DIR wins, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", os.path.dirname(OUTPUT_PATH))


def report_success(path, text):
    """Print the write summary line and the entry itself."""
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print(f"wrote {path}: {len(text)} characters, sha256 {digest}")
    print(text)


def main():
    """Validate the entry, then write it to /output/entry.txt."""
    error = validate(ENTRY)
    if error is not None:
        print(f"gate failed: {error}", file=sys.stderr)
        return 1
    path = write_entry(ENTRY, resolve_out_dir())
    if not verify_written(path, ENTRY):
        print("entry.txt round-trip mismatch", file=sys.stderr)
        return 1
    report_success(path, ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
