#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — entry program.

Reads the AI-generated kitten picture shipped next to this file
(kitten.jpg) and copies it, unchanged, to /output/entry.png.

Deterministic, stdlib only: no network, no clock, no randomness.
"""

import hashlib
import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source_path = os.path.join(here, "kitten.jpg")
    out_dir = "/output"
    out_path = os.path.join(out_dir, "entry.png")

    with open(source_path, "rb") as handle:
        picture = handle.read()

    if not picture.startswith(b"\xff\xd8\xff"):
        print("error: kitten.jpg is not a JPEG image", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)

    with open(out_path, "wb") as handle:
        handle.write(picture)

    # Re-read the output and confirm it matches the source byte for byte,
    # so a partial or truncated write is never reported as success.
    with open(out_path, "rb") as handle:
        written = handle.read()

    if written != picture:
        print("error: /output/entry.png differs from kitten.jpg", file=sys.stderr)
        return 1

    digest = hashlib.sha256(picture).hexdigest()
    print("wrote %s (%d bytes, sha256 %s)" % (out_path, len(picture), digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
