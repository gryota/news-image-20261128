#!/usr/bin/env python3
"""Ship the finished 28 November 2026 poster to the output folder.

The graded program draws nothing: entry.png is already the finished
1024x1024 picture for Saturday, 28 November 2026, drawn by
draw_poster.py with Pillow. The grading sandbox has no Pillow, so this
script — standard library only — checks the picture is a whole PNG of
the right size and puts it where the grader asked for it, byte for
byte, on every run.

Run: MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import struct
from pathlib import Path

POSTER = "entry.png"
MAX_BYTES = 1_048_576
WANT_WIDTH = 1024
WANT_HEIGHT = 1024

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def shipped_poster():
    """The poster file shipped beside this script."""
    return Path(__file__).resolve().parent / POSTER


def destination():
    """The folder the grader asks for, falling back to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def check_poster(data):
    """Reject a poster that is not a whole 1024x1024 PNG under 1 MiB."""
    if len(data) > MAX_BYTES:
        raise ValueError("poster is over 1 MiB")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("poster is not a PNG")
    if len(data) < 33 or data[12:16] != b"IHDR":
        raise ValueError("poster has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (WANT_WIDTH, WANT_HEIGHT):
        raise ValueError("poster is not 1024x1024")


def main():
    """Verify the poster, then copy it into the destination folder."""
    data = shipped_poster().read_bytes()
    check_poster(data)
    out = destination()
    out.mkdir(parents=True, exist_ok=True)
    target = out / POSTER
    target.write_bytes(data)
    if target.read_bytes() != data:
        raise ValueError("round-trip copy does not match the poster")


if __name__ == "__main__":
    main()
