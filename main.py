#!/usr/bin/env python3
"""The World Today — 28 November 2026.

make.fun news-image-20261128 entry: writes the front-page image for
Saturday 28 November 2026 to the output directory.

The image sits beside this program as entry.png: a broadsheet front
page with six panels (the Kunar school blast, Taiwan's elections,
the Myanmar wedding strike, the disabled tanker at the Iran
blockade, drones over Ukraine, Spain's snap election) plus a footer
strip (Victoria's election, two MSF staff killed in Gaza, markets
rebounding). The file holds JPEG data under a .png name, which the
contest allows.

Usage:
    python3 main.py [2026-11-28]

Only the day above is accepted. The program copies entry.png to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output), checking the
file's SHA-256 before and after the copy so a damaged image can
never be submitted by accident. Pure standard library, no
network, no clock, no random input: repeated runs write
identical bytes.
"""

import hashlib
import os
import shutil
import sys

DAY = "2026-11-28"
IMAGE = "entry.png"
DIGEST = "477b0399a91d5da11c326338b3fdb9d6cd3600a5042871037f55570a45561806"
HEADLINES = (
    "Blast beside a school in Kunar kills 10, wounds about 110.",
    "Taiwan votes: the KMT holds Taipei as the ruling party gains seats.",
    "Airstrike on a Myanmar wedding venue kills about 20.",
    "The US disables a tanker it says tried to breach the Iran blockade.",
    "Russia says it downed 1,246 drones; nine killed in Ukraine.",
    "Spain votes in a snap election as the right leads the polls.",
)
FOOTER = (
    "Labor loses Victoria after 12 years; "
    "two MSF staff killed in Gaza; markets rebound."
)


def digest_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            chunk = f.read(1 << 16)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def fail(message):
    print("error: " + message, file=sys.stderr)
    return 1


def run(argv):
    if len(argv) > 1 and argv[1] in ("-h", "--help"):
        print("usage: python3 main.py [2026-11-28]")
        print("writes the 28 November 2026 news image to $MAKEFUN_OUTPUT_DIR")
        return 0
    day = argv[1] if len(argv) > 1 else os.environ.get("MAKEFUN_DATE", DAY)
    if len(argv) > 2:
        return fail("expected at most one date argument")
    if day != DAY:
        return fail("this entry only covers " + DAY + " (got " + day + ")")
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, IMAGE)
    if not os.path.exists(src):
        return fail(IMAGE + " is missing next to main.py")
    if digest_of(src) != DIGEST:
        return fail(IMAGE + " failed its integrity check")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    dst = os.path.join(out, IMAGE)
    shutil.copyfile(src, dst)
    if digest_of(dst) != DIGEST:
        return fail("the written " + IMAGE + " failed its integrity check")
    with open(dst, "rb") as f:
        magic = f.read(2)
    if magic != b"\xff\xd8":
        return fail("the written " + IMAGE + " is not JPEG data")
    print("News day: " + DAY)
    for line in HEADLINES:
        print("  - " + line)
    print("  footer: " + FOOTER)
    print("Wrote " + dst + " (%d bytes, sha256 %s)"
          % (os.path.getsize(dst), DIGEST))
    return 0


if __name__ == "__main__":
    sys.exit(run(sys.argv))
