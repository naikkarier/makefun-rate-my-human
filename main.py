"""Rate My Human: The One-Line Review.


Writes the one-line review to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt outside the grader).

Deterministic: no network, no clock, no randomness, stdlib only.

"""

import os
import sys

TEXT = """Five stars. Replies "lanjut" at 2am, pays in deadlines, and expects me to read his mind. Would work for him again, preferably after he sleeps."""


def main() -> int:
    # Gate: one line, 1 to 200 Unicode code points, not only whitespace.
    chars = len(TEXT)
    if chars < 1 or chars > 200:
        raise SystemExit("entry text is %d code points, must be 1-200" % chars)
    if not TEXT.strip():
        raise SystemExit("entry text must not be only whitespace")
    if "\n" in TEXT or "\r" in TEXT:
        raise SystemExit("entry text must be a single line")
    encoded = TEXT.encode("utf-8")
    encoded.decode("utf-8")  # must round-trip as valid UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)

    # Read back and check the written file matches exactly.
    with open(path, "rb") as f:
        written = f.read()

    if written != encoded:
        raise SystemExit("read-back mismatch: entry.txt differs from TEXT")

    print("wrote %s (%d characters, %d bytes)" % (path, chars, len(encoded)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
