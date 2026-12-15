#!/usr/bin/env python3
"""Write the fridge's 3am text message to entry.txt.

The owner came in for water. The fridge, being the only light
in the kitchen, witnessed what actually happened.
"""

import os
import sys
from pathlib import Path

TIMESTAMP = "3:04am"
ACCUSATION = (
    "you came for water, left with cheesecake, "
    "and wouldn't make eye contact."
)
VERDICT = "I saw everything. I was the light."


def build_text() -> str:
    # Collapse any wrapping whitespace from the constants so the
    # message reads like one text, sent once, at 3:04am.
    return " ".join(f"{TIMESTAMP} \u2014 {ACCUSATION} {VERDICT}".split())


def main() -> int:
    text = build_text()
    if "\n" in text or not text.strip():
        print("text must be one non-empty line", file=sys.stderr)
        return 1
    # It is a 3am text or it is nothing; keep the timestamp honest.
    if not text.startswith("3:"):
        print("text lost its 3am timestamp", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes((text + "\n").encode("utf-8"))
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
