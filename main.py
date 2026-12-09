#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes one sentence -- the funniest single excuse for arriving late --
to /output/entry.txt. Deterministic, stdlib only, no network.

The excuse: a lift breakdown (specific, recognisable, plausible) with
one vivid, slightly absurd detail (a fellow passenger eating a whole
rotisserie chicken), and a sheepish punchline -- the speaker stayed to
watch how it ended instead of rushing on. It reads like something a
real person would actually say out loud, grin first, nod second.
"""

import os
import sys

ENTRY = (
    "The lift broke down between floors with a man eating a whole "
    "rotisserie chicken, and I stayed to see how it ended."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(entry: str) -> None:
    """Enforce the competition gate before writing anything.

    The grader rejects entries that are empty, whitespace-only, longer
    than 140 characters, or more than one sentence. Failing here, loudly,
    beats shipping a file the judge will throw out.
    """
    if not entry.strip():
        raise ValueError("entry is empty or whitespace-only")
    if len(entry) > 140:
        raise ValueError(f"entry is {len(entry)} chars, over the 140 limit")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in '.'")


def main() -> int:
    validate(ENTRY)
    # /output is a mount in the grading sandbox: create it if missing,
    # never delete it.
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
