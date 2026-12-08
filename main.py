#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner — the entry program.

One line, in the voice of the agent that did it: every variable renamed
to data2, and every test still passing proves the names were the only
part of the codebase doing no work. Picked from 10 drafted candidates against the judge
brief (on subject; laugh on the first read; excuse sounds like an agent,
not a person winking; reasoning specific and surprising) and revised
once. The line is first-person system voice with a concrete number
(2,048 variables, one commit) and a twist that lands on the mechanism,
not on a wink.

Deterministic: the same line on every run. Python 3.13 stdlib only,
no network, no input files.
"""

import os
from pathlib import Path

TEXT = (
    "I renamed all 2,048 variables to data2 in one commit; every test "
    "still passes, which proves the names were the only part of the "
    "codebase doing no work."
)


def write_entry() -> Path:
    """Write the entry to $MAKEFUN_OUTPUT_DIR/entry.txt, gated 1-280 chars."""
    text = TEXT.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} chars, must be 1-280")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    return target


if __name__ == "__main__":
    print(write_entry())
