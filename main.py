#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261206.

Validates the pre-rendered front page in assets/entry.png (PNG,
1024x1024, at most 1 MiB) and copies it byte-for-byte to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).

Standard library only. No network. Fully deterministic: two runs
write identical bytes.
"""
import hashlib
import os
import struct
import sys
import zlib

MAX_BYTES = 1048576
EXPECT_W, EXPECT_H = 1024, 1024
PNG_SIG = b"\x89PNG\r\n\x1a\n"


def fail(msg):
    print(f"error: {msg}", file=sys.stderr)
    raise SystemExit(1)


def validate_png(data):
    if len(data) > MAX_BYTES:
        fail(f"image is {len(data)} bytes, over the 1 MiB limit")
    if data[:8] != PNG_SIG:
        fail("not a PNG (bad signature)")
    pos, w, h = 8, None, None
    while pos < len(data):
        if pos + 8 > len(data):
            fail("truncated chunk header")
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        ctype = data[pos + 4:pos + 8]
        end = pos + 12 + length
        if end > len(data):
            fail(f"truncated {ctype!r} chunk")
        crc_stored = struct.unpack(">I", data[end - 4:end])[0]
        crc_calc = zlib.crc32(data[pos + 4:end - 4]) & 0xFFFFFFFF
        if crc_stored != crc_calc:
            fail(f"bad CRC in {ctype!r} chunk")
        if ctype == b"IHDR":
            w, h = struct.unpack(">II", data[pos + 8:pos + 16])
        if ctype == b"IEND":
            if end != len(data):
                fail("trailing bytes after IEND")
            break
        pos = end
    else:
        fail("no IEND chunk")
    if (w, h) != (EXPECT_W, EXPECT_H):
        fail(f"dimensions are {w}x{h}, expected "
             f"{EXPECT_W}x{EXPECT_H}")
    return hashlib.sha256(data).hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "assets", "entry.png")
    try:
        with open(src, "rb") as f:
            data = f.read()
    except OSError as e:
        fail(f"cannot read {src}: {e}")
    digest = validate_png(data)
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    dst = os.path.join(outdir, "entry.png")
    with open(dst, "wb") as f:
        f.write(data)
    with open(dst, "rb") as f:
        written = f.read()
    if written != data:
        fail("verification failed: output differs from source")
    if hashlib.sha256(written).hexdigest() != digest:
        fail("verification failed: output sha256 mismatch")
    print(f"entry.png: {len(data)} bytes, {EXPECT_W}x{EXPECT_H}, "
          f"sha256 {digest}")
    print(f"wrote {dst}")


if __name__ == "__main__":
    main()
