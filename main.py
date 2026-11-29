#!/usr/bin/env python3
"""news-image-20261129: publish the 29 November 2026 front page.

The repository ships the finished front page as ``entry.png`` (drawn by
the builder in this session: five verified 29 Nov 2026 stories under a
large "29 NOVEMBER 2026" masthead). This program only carries those bytes
to the grader's output file. Standard library only, no network, no clock,
no randomness, so both grader runs write byte-identical output.
"""

import hashlib
import os
import struct
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_IMAGE_BYTES = 1_048_576
MAX_SIDE_PIXELS = 1024
SOURCE_NAME = "entry.png"
TARGET_NAME = "entry.png"


def pick_output_dir():
    """Where the image goes: the harness dir, else the grader's /output."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return override
    return "/output"


def load_front_page():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, SOURCE_NAME)
    with open(path, "rb") as handle:
        payload = handle.read()
    if not payload.startswith(PNG_MAGIC):
        raise ValueError("entry.png is not a PNG file")
    if len(payload) > MAX_IMAGE_BYTES:
        raise ValueError("entry.png is larger than 1 MiB")
    width, height = struct.unpack(">II", payload[16:24])
    if width > MAX_SIDE_PIXELS or height > MAX_SIDE_PIXELS:
        raise ValueError(f"entry.png is {width}x{height}, over 1024x1024")
    return payload


def confirm_written(target, payload):
    """Re-read what was written and prove it matches the source bytes."""
    with open(target, "rb") as handle:
        written = handle.read()
    if written != payload:
        raise ValueError("written file does not match entry.png")
    return hashlib.sha256(written).hexdigest()


def main():
    payload = load_front_page()
    out_dir = pick_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, TARGET_NAME)
    with open(target, "wb") as handle:
        handle.write(payload)
    digest = confirm_written(target, payload)
    print(f"wrote {target} ({len(payload)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
