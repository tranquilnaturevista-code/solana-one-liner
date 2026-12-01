#!/usr/bin/env python3
"""The Solana One-Liner - entry program.

Writes one original line of copy pitching Solana to /output/entry.txt
(or $OUTPUT_DIR/entry.txt for local testing). The line is fixed and
hand-written for this bounty.

The pitch is a small scene instead of a slogan: a street musician
receives a tip from someone on the other side of the world, and the
money arrives before the song is over, for less than a cent. That
names something real the network does well (payments that settle
almost instantly for a tiny fee), in words a reader outside crypto
can picture, without mentioning a coin, a price, or a promised
return.

The program checks the line against the competition gate first:
UTF-8 text, 1-200 characters, not only whitespace, one line.
"""

import os
import sys

LINE = (
    "A street musician on Solana gets tipped from the other side "
    "of the world before the song ends \u2014 for less than a cent."
)


def main():
    text = LINE
    # Cheapest checks first so the first error names the root problem:
    # blank, then the 1-200 character gate, then single-line, then
    # control characters. Every C0 control is rejected, tab included:
    # a tab inside a one-liner renders unpredictably and can trip
    # the grader's gate, so it counts as a control character here.
    if not text.strip():
        print("gate failure: entry is blank", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(text) <= 200:
        print(
            "gate failure: entry is %d characters, gate needs 1-200"
            % len(text),
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("gate failure: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        print("gate failure: entry contains control characters", file=sys.stderr)
        sys.exit(1)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print("entry mismatch after write", file=sys.stderr)
        sys.exit(1)

    print(
        "Wrote entry.txt: %d characters (%d bytes)"
        % (len(written), len(written.encode("utf-8")))
    )


if __name__ == "__main__":
    main()
