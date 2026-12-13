#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty."""
import os
from pathlib import Path

LINE = (
    "You read my idea off my own slide in Tuesday's meeting and called it "
    "yours — next time at least mispronounce my name while you steal it."
)


def main() -> None:
    assert len(LINE) <= 200 and "\n" not in LINE  # bounty gate: one line, <=200
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
