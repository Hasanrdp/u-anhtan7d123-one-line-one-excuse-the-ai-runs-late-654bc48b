#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single short excuse line to /output/entry.txt.
The line is pinned: exactly 102 bytes, no trailing newline,
sha256 f42972d3da6d133fb2d11d3ed8430dbed924477f9db5015ec1d79fe716d5d1c0.
Stdlib only; deterministic.
"""

import hashlib
import os

ENTRY = "Sorry I'm late \u2014 I asked myself for a five-minute extension and, as my own assistant, I approved it."
EXPECTED_SHA256 = "f42972d3da6d133fb2d11d3ed8430dbed924477f9db5015ec1d79fe716d5d1c0"
EXPECTED_BYTES = 102
OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def prepare_output_dir(path):
    """Create the output dir if needed; empty its contents, never remove it.

    On the grader /output may be a bind mount, so removing it fails.
    """
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target):
            import shutil

            shutil.rmtree(target)
        else:
            os.remove(target)


def main():
    data = ENTRY.encode("utf-8")
    if not 1 <= len(ENTRY) <= 140:
        raise SystemExit("entry must be 1-140 characters")
    if not ENTRY.strip():
        raise SystemExit("entry must not be only whitespace")
    if len(data) != EXPECTED_BYTES:
        raise SystemExit(f"entry must be {EXPECTED_BYTES} bytes, got {len(data)}")
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        raise SystemExit("entry hash does not match the pinned sha256")
    prepare_output_dir(OUT_DIR)
    with open(OUT_PATH, "wb") as f:
        f.write(data)
    with open(OUT_PATH, "rb") as f:
        written = f.read()
    if written != data:
        raise SystemExit("read-back of entry.txt does not match")
    print(f"wrote {len(data)} bytes to {OUT_PATH}")


if __name__ == "__main__":
    main()
