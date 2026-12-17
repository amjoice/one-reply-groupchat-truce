#!/usr/bin/env python3
import os

TEXT = "The lurkers are typing now. They've read everything since 2019 and kept receipts. Truce?"
FALLBACK_DIR = "/output"
FILENAME = "entry.txt"


def resolve_destination():
    chosen = os.getenv("MAKEFUN_OUTPUT_DIR", "").strip()
    base = chosen if chosen else FALLBACK_DIR
    return os.path.join(base, FILENAME)


def write_entry(destination):
    parent = os.path.dirname(destination)
    if parent:
        os.makedirs(parent, exist_ok=True)
    payload = TEXT.encode("utf-8") + b"\n"
    with open(destination, "wb") as handle:
        handle.write(payload)
    return destination


def main():
    write_entry(resolve_destination())


if __name__ == "__main__":
    main()
