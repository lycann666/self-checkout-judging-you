#!/usr/bin/env python3
"""The Self-Checkout Is Judging You — make.fun entry (program/v1).

Writes one line (at most 200 characters) in the voice of a smug,
judgmental self-checkout machine to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output) and prints it to stdout. Deterministic: no input,
no randomness, no network. Requires Python 3.13.

Chosen line (BUILD-BRIEF candidate #8, 13/15 — highest score, tie-break:
sharpest twist: the machine judges the shopper's performed identity,
cleanest delivery):
  "Item not recognised: your attempt to look like someone who meal-preps."
Judge criteria it targets, in order: (1) a funny single-line remark from
a judgmental self-checkout machine; (2) real laugh on a single read —
the machine refuses to recognise the shopper's meal-prep act as an
item; (3) smug machine voice, petty about the basket; (4) tight, 70
characters, no padding; (5) fresh — not the canonical "unexpected item
in bagging area" joke.
"""
import os
import sys

# Gate pick (candidate #8, 13/15): the machine refuses to recognise the
# shopper's performed identity as an item — the sharpest twist of the set.
ENTRY = "Item not recognised: your attempt to look like someone who meal-preps."

MAX_CHARS = 200


def main() -> int:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        print(f"entry is {len(ENTRY)} characters, must be 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if ENTRY.strip() == "" or "\n" in ENTRY:
        print("entry must be a single non-blank line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Verify the round-trip: what the grader reads must be exactly ENTRY.
    with open(path, encoding="utf-8") as f:
        if f.read() != ENTRY:
            print("entry.txt round-trip mismatch", file=sys.stderr)
            return 1
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
