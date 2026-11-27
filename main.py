"""Entry program for the make.fun news-image-20261126 bounty.

The repository ships a finished 1024x1024 poster, entry.png, summing up
Thursday 26 November 2026 in one image. This program's only job is to
place an exact copy of that poster at $MAKEFUN_OUTPUT_DIR/entry.png so
the grader can look at it. It uses nothing but the standard library and
never touches the network, so running it twice writes the same bytes.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

LIMIT_BYTES = 1024 * 1024
PNG_SIG = bytes([0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A])
JPG_SIG = bytes([0xFF, 0xD8, 0xFF])


def fail(msg):
    sys.stderr.write("error: " + msg + "\n")
    sys.exit(1)


def looks_like_image(data):
    return data.startswith(PNG_SIG) or data.startswith(JPG_SIG)


def sha256_hex(data):
    return hashlib.sha256(data).hexdigest()


def run():
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    if not src.exists():
        fail("no entry.png next to main.py: " + str(src))
    blob = src.read_bytes()
    if len(blob) > LIMIT_BYTES:
        fail("entry.png is %d bytes, over the 1 MiB cap" % len(blob))
    if not looks_like_image(blob):
        fail("entry.png is neither PNG nor JPEG by magic bytes")

    dest_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "entry.png"
    shutil.copyfile(src, dest)

    # The grader runs this program twice and compares the two outputs
    # byte for byte, so prove the copy is exact before exiting.
    if sha256_hex(dest.read_bytes()) != sha256_hex(blob):
        fail("entry.png copy differs from the source")


if __name__ == "__main__":
    run()
