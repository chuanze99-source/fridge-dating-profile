#!/usr/bin/env python3
"""Write the fridge-written dating profile line to entry.txt.

The fridge vouches for its owner with evidence only it can see:
three mustards, neglected spinach, and one ancient mystery container.

The grader runs this program and reads /output/entry.txt. For local
testing, set MAKEFUN_OUTPUT_DIR to a writable directory instead.
"""

import os
from pathlib import Path

LINE = (
    "Seeking a partner for my owner: loyal, keeps three mustards, waters "
    "the spinach by ignoring it, and has a mystery container older than "
    "most relationships."
)


def main() -> None:
    # The gate accepts one line of 1 to 200 characters, no links.
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    assert "http" not in LINE and "@" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
