"""Place the 6 December 2026 front page where the grader looks.

entry.png already holds the finished page: poster.html drew the
1024 by 1024 newspaper front and a headless browser captured it.
This program does nothing creative. It reads those bytes, confirms
they really are a PNG of the required size and under the size cap,
and copies them to the output folder the harness provides. It uses
no network, reads no clock and rolls no dice, so a second run
produces exactly the same bytes as the first.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

PNG_MAGIC = bytes([0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A])
MAX_BYTES = 1024 * 1024
WANT_WIDTH = 1024
WANT_HEIGHT = 1024


def fail(message):
    """Report a problem and signal failure."""
    print("error: " + message, file=sys.stderr)
    return 1


def check_png(blob):
    """Confirm blob is a 1024x1024 PNG under the cap; return its size."""
    if blob[:8] != PNG_MAGIC:
        return fail("entry.png is not a PNG file")
    if len(blob) > MAX_BYTES:
        return fail("entry.png is %d bytes, over the 1 MiB cap" % len(blob))
    width = int.from_bytes(blob[16:20], "big")
    height = int.from_bytes(blob[20:24], "big")
    if width != WANT_WIDTH or height != WANT_HEIGHT:
        return fail("entry.png is %dx%d, expected 1024x1024" % (width, height))
    return 0


def main():
    """Copy the verified front page into the output directory."""
    source = Path(__file__).parent / "entry.png"
    blob = source.read_bytes()
    verdict = check_png(blob)
    if verdict != 0:
        return verdict
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"
    shutil.copyfile(source, target)
    short = hashlib.sha256(blob).hexdigest()[:16]
    print("wrote %s (%d bytes, sha256 %s)" % (target, len(blob), short))
    return 0


if __name__ == "__main__":
    sys.exit(main())
