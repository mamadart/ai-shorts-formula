#!/usr/bin/env python3
"""Ship the judged entry text to the grading output path, byte for byte."""

import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.txt")
    with open(source, "rb") as handle:
        payload = handle.read()
    if not payload.strip():
        print("entry.txt is blank; refusing to ship an empty entry", file=sys.stderr)
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as handle:
        handle.write(payload)


if __name__ == "__main__":
    main()
