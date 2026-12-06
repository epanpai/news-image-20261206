#!/usr/bin/env python3
"""news-image-20261206 entrypoint.

Reads the front page this repository ships (assets/entry.png), makes
sure it is a well-formed 1024x1024 PNG under the 1 MiB cap, and emits
an exact copy as $MAKEFUN_OUTPUT_DIR/entry.png (or /output/entry.png).

Pure standard library, no network access, no randomness, no clock:
running it twice produces byte-identical output.
"""
import binascii
import hashlib
import os
import struct
import sys
from pathlib import Path

LIMIT_BYTES = 1_048_576
SIZE_W, SIZE_H = 1024, 1024
MAGIC = b"\x89PNG\r\n\x1a\n"


def die(reason):
    sys.stderr.write("entry error: " + reason + "\n")
    sys.exit(1)


def check_png(buf):
    """Walk every chunk; return (width, height, sha256) or exit."""
    total = len(buf)
    if total > LIMIT_BYTES:
        die(f"PNG is {total} bytes, over the {LIMIT_BYTES} byte cap")
    if buf[:8] != MAGIC:
        die("first 8 bytes are not the PNG magic")
    cursor = 8
    width = height = None
    saw_end = False
    while cursor < total:
        if cursor + 8 > total:
            die("chunk header cut off mid-file")
        (size,) = struct.unpack_from(">I", buf, cursor)
        kind = bytes(buf[cursor + 4:cursor + 8])
        body_end = cursor + 8 + size
        if body_end + 4 > total:
            die(f"chunk {kind!r} runs past the end of the file")
        (stored,) = struct.unpack_from(">I", buf, body_end)
        # binascii.crc32 covers the chunk type + data, exactly as the
        # PNG spec defines the stored CRC.
        actual = binascii.crc32(buf[cursor + 4:body_end]) & 0xFFFFFFFF
        if stored != actual:
            die(f"CRC mismatch in {kind!r} chunk")
        if kind == b"IHDR":
            (width, height) = struct.unpack_from(">II", buf, cursor + 8)
        if kind == b"IEND":
            saw_end = True
            if body_end + 4 != total:
                die("junk bytes follow the IEND chunk")
            break
        cursor = body_end + 4
    if not saw_end:
        die("no IEND chunk found")
    if (width, height) != (SIZE_W, SIZE_H):
        die(f"image is {width}x{height}, need {SIZE_W}x{SIZE_H}")
    return width, height, hashlib.sha256(buf).hexdigest()


def run():
    root = Path(__file__).resolve().parent
    source = root / "assets" / "entry.png"
    if not source.is_file():
        die(f"missing {source}")
    payload = source.read_bytes()
    width, height, digest = check_png(payload)
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"
    target.write_bytes(payload)
    echoed = target.read_bytes()
    if echoed != payload:
        die("round-trip check failed: output is not the source bytes")
    if hashlib.sha256(echoed).hexdigest() != digest:
        die("round-trip check failed: output digest moved")
    print(f"ok: entry.png {len(payload)} bytes {width}x{height} "
          f"sha256={digest}")
    print(f"ok: wrote {target}")


if __name__ == "__main__":
    run()
