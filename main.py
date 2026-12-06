"""Courier for the 6 December 2026 news image.

The front page lives in entry.png already: poster.html draws the
1024x1024 newspaper page and a headless browser screenshotted it.
This script only places those bytes where the harness expects them,
after confirming the file is a real PNG of the right size and under
the cap. No network, no clock, no randomness, so two runs agree
byte for byte.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path


def main() -> int:
    """Verify entry.png and copy it to the output directory."""
    here = Path(__file__).parent
    src = here / "entry.png"
    raw = src.read_bytes()
    # PNG signature, written out byte by byte: 89 50 4E 47 0D 0A 1A 0A
    sig = bytes((0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A))
    if raw[:8] != sig:
        print("error: entry.png is not a PNG file", file=sys.stderr)
        return 1
    if len(raw) > 1048576:
        print(f"error: entry.png is {len(raw)} bytes, over the 1 MiB cap", file=sys.stderr)
        return 1
    # The IHDR chunk starts at byte 8; its data holds width then height,
    # each four bytes big-endian, starting at offsets 16 and 20.
    w = int.from_bytes(raw[16:20], "big")
    h = int.from_bytes(raw[20:24], "big")
    if (w, h) != (1024, 1024):
        print(f"error: entry.png is {w}x{h}, expected 1024x1024", file=sys.stderr)
        return 1
    outdir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    outdir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, outdir / "entry.png")
    digest = hashlib.sha256(raw).hexdigest()[:16]
    print(f"wrote {outdir / 'entry.png'} ({len(raw)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
