#!/usr/bin/env python3
"""Tiny Robot Coffee Buddy — make.fun entry program.

Writes the entry picture to /output/entry.png. The picture ships in this
repository as entry.png (1024x1024 PNG, drawn for this bounty); this program
copies its bytes verbatim, so every run produces a byte-identical file.
No network, no third-party libraries: only the Python standard library.
"""

import hashlib
import os
import sys

EXPECTED_SHA256 = "024ba6f18bd38ec68365e9b2323f2c11b8156abcdfb48656ce8bff8b00ed5d22"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
OUTPUT_PATH = "/output/entry.png"


def source_path():
    """The shipped picture, next to this file (falling back to the cwd)."""
    here = os.path.dirname(os.path.abspath(__file__))
    candidate = os.path.join(here, "entry.png")
    if os.path.isfile(candidate):
        return candidate
    return os.path.join(os.getcwd(), "entry.png")


def read_picture(path):
    with open(path, "rb") as handle:
        data = handle.read()
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png is not a PNG file")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError("entry.png does not match the shipped picture")
    return data


def write_output(data):
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(data)
    # Read the result back: the gate must see exactly the shipped bytes.
    with open(OUTPUT_PATH, "rb") as handle:
        if handle.read() != data:
            raise OSError("written entry.png differs from the shipped picture")


def main():
    try:
        data = read_picture(source_path())
    except (OSError, ValueError) as err:
        print(f"tiny-robot-coffee-buddy: {err}", file=sys.stderr)
        return 1
    write_output(data)
    print(f"wrote {OUTPUT_PATH} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
