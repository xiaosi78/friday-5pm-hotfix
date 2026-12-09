#!/usr/bin/env python3
"""Write the Friday 5 PM hotfix commit message to entry.txt.

Writes exactly one line -- the git commit message for a Friday 5 PM
production hotfix -- to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt), with no trailing newline. Uses only the standard
library. After writing, the file is read back and verified byte for
byte against the message; the byte count and SHA-256 are printed.
"""

import argparse
import hashlib
import os
import sys

MESSAGE = "fix: undo Friday's config push; all 8,412 users are now admin and admin is locked out"


def validate(message):
    if not 1 <= len(message) <= 100:
        raise ValueError(
            "message must be 1-100 characters, got %d" % len(message)
        )
    if message != message.strip():
        raise ValueError("message must not have leading or trailing whitespace")
    if "\n" in message or "\r" in message:
        raise ValueError("message must not contain a newline")


def default_out_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the Friday 5 PM hotfix commit message to entry.txt."
    )
    parser.add_argument(
        "--out",
        default=None,
        help="write to this path instead of $MAKEFUN_OUTPUT_DIR/entry.txt",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="only validate the message, do not write anything",
    )
    args = parser.parse_args(argv)

    try:
        validate(MESSAGE)
    except ValueError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 2
    data = MESSAGE.encode("utf-8")
    digest = hashlib.sha256(data).hexdigest()

    if args.check:
        print(MESSAGE)
        print("check ok: %d characters, %d bytes, sha256 %s"
              % (len(MESSAGE), len(data), digest))
        return 0

    out_path = args.out or default_out_path()
    parent = os.path.dirname(os.path.abspath(out_path))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(data)

    with open(out_path, "rb") as f:
        written = f.read()
    if written != data:
        print("verification failed: file bytes differ from message", file=sys.stderr)
        return 1

    print(MESSAGE)
    print("wrote %s: %d bytes, sha256 %s" % (out_path, len(data), digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
