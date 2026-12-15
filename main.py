"""Write the entry line: a 3 a.m. text from the fridge to its owner."""

import os
from pathlib import Path

# The line is assembled from fragments so each beat can be revised on its own:
# the texting opener, the timestamp, the visit count, and the ultimatum.
FRAGMENTS = [
    "u up? It's your fridge —",
    "3:12 a.m.,",
    "fourth opening since 3:00,",
    "so either take the leftover curry",
    "or admit you just miss my light.",
]


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    output_dir.mkdir(parents=True, exist_ok=True)
    line = " ".join(FRAGMENTS)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
