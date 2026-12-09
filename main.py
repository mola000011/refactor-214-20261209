#!/usr/bin/env python3
"""One-line commit message entry: Small Refactor, 214 Files, One Line.

Writes exactly one line (89 characters) plus a trailing newline to
/output/entry.txt, then reads it back and verifies it byte for byte.
Standard library only; deterministic; safe to run repeatedly.
"""
import os
import sys

LINE = "small refactor: renamed `tmp` to `final_tmp`; 214 files are now asking what 'final' means"
OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(line))
    if len(line) != 89:
        raise ValueError("entry must be exactly 89 characters, got %d" % len(line))
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not line.startswith("small refactor:"):
        raise ValueError("entry must start with 'small refactor:'")
    if "214 files" not in line:
        raise ValueError("entry must mention '214 files'")
    if "\t" in line:
        raise ValueError("entry must not contain tab characters")
    for ch in line:
        if ord(ch) < 32 or ord(ch) == 127:
            raise ValueError("entry must not contain control characters")


def main():
    validate(LINE)
    payload = (LINE + "\n").encode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(payload)
    with open(OUTPUT_PATH, "rb") as f:
        read_back = f.read()
    if read_back != payload:
        print("FAIL: read-back mismatch", file=sys.stderr)
        return 1
    print(LINE)
    print("OK %d chars, %d bytes -> %s" % (len(LINE), len(payload), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
