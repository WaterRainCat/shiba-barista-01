"""Shiba Barista Latte Art Sprint entry.

Writes the original picture shipped with this repository to
/output/entry.png. The competition gate accepts a whole PNG or JPEG
image, 1024x1024 and at most 1 MiB; entry.jpg is a 1024x1024 JPEG
(~0.32 MiB), so it is copied through unchanged -- no re-encoding,
which keeps the artwork byte-for-byte identical to the original.

Only the standard library is used, so the entry runs in a bare
``python3 -P -s main.py`` gate environment with no installed packages.
"""

import os
import shutil
import sys

# Gate limit: the delivered image must be at most 1 MiB.
MAX_BYTES = 1024 * 1024

# Magic numbers for the two formats the gate accepts.
JPEG_MAGIC = b"\xff\xd8\xff"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def validate_source(src: str) -> int:
    """Check the shipped picture exists and fits the gate rules.

    Returns the source size in bytes. Raises SystemExit with a clear
    message instead of a raw traceback when something is wrong, so a
    broken checkout fails loudly rather than delivering a bad entry.
    """
    if not os.path.isfile(src):
        raise SystemExit(f"error: source picture not found: {src}")
    size = os.path.getsize(src)
    if size == 0:
        raise SystemExit(f"error: source picture is empty: {src}")
    if size > MAX_BYTES:
        raise SystemExit(
            f"error: source picture is {size} bytes, over the 1 MiB gate limit"
        )
    with open(src, "rb") as fh:
        header = fh.read(len(PNG_MAGIC))
    if not (header.startswith(JPEG_MAGIC) or header.startswith(PNG_MAGIC)):
        raise SystemExit(f"error: source picture is not a JPEG or PNG: {src}")
    return size


def pick_output_dir(here: str) -> str:
    """Prefer /output (where the gate looks); fall back to ./output."""
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output"
    except OSError:
        fallback = os.path.join(here, "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main() -> None:
    # Resolve paths from this file's location, not the caller's cwd,
    # so the entry works no matter where it is launched from.
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")

    src_size = validate_source(src)
    dst = os.path.join(pick_output_dir(here), "entry.png")
    shutil.copyfile(src, dst)

    # Verify the copy landed intact before reporting success.
    dst_size = os.path.getsize(dst)
    if dst_size != src_size:
        raise SystemExit(
            f"error: copy size mismatch ({dst_size} != {src_size} bytes)"
        )
    print(f"wrote {dst} ({dst_size} bytes)")


if __name__ == "__main__":
    sys.exit(main())
