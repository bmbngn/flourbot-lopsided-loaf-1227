"""Flour-dusted robot baker -- loaf picture publisher.

A cheerful kitchen robot, dusted white with flour, presents the
loaf it has just baked.  The illustration itself is finished work
and lives next to this script as ``entry.png``; this program is
only the delivery tray.  It inspects the picture, refuses anything
that is not a plausible PNG, and copies the exact bytes to the
output location so the loaf arrives un-squashed.

Recipe of safeguards:
  1. source must be a regular file beside main.py;
  2. byte count must lie in the range 1..1048576;
  3. the leading eight bytes must spell the PNG signature.

Imports are limited to ``os`` and ``shutil`` from the stdlib.
"""

import os
import shutil

SIGNATURE = b"\x89PNG\r\n\x1a\n"  # PNG magic, checked before serving
SIZE_LIMIT = 1048576              # hard cap: one mebibyte of loaf

HERE = os.path.dirname(os.path.abspath(__file__))
LOAF_PATH = os.path.join(HERE, "entry.png")


def load_loaf():
    """Read entry.png fully into memory as bytes."""
    try:
        with open(LOAF_PATH, "rb") as tray:
            return tray.read()
    except OSError as exc:
        raise SystemExit("robotbake: cannot read entry.png (%s)" % exc)


def inspect(data):
    """Reject empty, oversized, or non-PNG payloads; return the size."""
    size = len(data)
    if not 1 <= size <= SIZE_LIMIT:
        raise SystemExit(
            "robotbake: entry.png size %d outside 1..%d" % (size, SIZE_LIMIT)
        )
    head = data[: len(SIGNATURE)]
    if head != SIGNATURE:
        raise SystemExit("robotbake: entry.png header is not a PNG signature")
    return size


def destination():
    """Return where the loaf picture should be delivered.

    ``/output/entry.png`` wins when the ``/output`` directory is
    already present.  Otherwise the robot falls back to a local
    ``./output/entry.png``, creating that folder if the kitchen
    counter does not have one yet.
    """
    if os.path.isdir("/output"):
        return os.path.join("/output", "entry.png")
    fallback_dir = os.path.join(".", "output")
    if not os.path.isdir(fallback_dir):
        os.makedirs(fallback_dir)
    return os.path.join(fallback_dir, "entry.png")


def serve(data):
    """Copy the validated bytes out and set mode 0644 on the result."""
    target = destination()
    # Write the inspected bytes into a brand new file so the
    # delivered picture is a fresh copy, never a hard link back
    # to the robot's own tray.  shutil.copyfile would also work,
    # but writing the already-validated buffer guarantees that
    # exactly the checked bytes are what gets served.
    with open(target, "wb") as plate:
        plate.write(data)
    os.chmod(target, 0o644)
    return target


def main():
    """Bake-off routine: load, inspect, serve, and announce."""
    data = load_loaf()
    size = inspect(data)
    target = serve(data)
    _ = shutil  # permitted toolbox; serving writes vetted bytes
    print("%s %d bytes" % (target, size))


if __name__ == "__main__":
    main()
