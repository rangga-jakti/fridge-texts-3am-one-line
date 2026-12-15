#!/usr/bin/env python3
"""Write one fridge text from 3:12 in the morning.

The scene is small and specific: the last dumpling eaten over the
open fridge door so no plate can testify, the light kept on like a
loyal accomplice, and then the fridge turns needy and asks for its
filter to be changed because it can taste everything now.
"""

import os
from pathlib import Path

LINE = (
    "3:12am. you ate the last dumpling over my open door so no plate "
    "could testify. i kept the light on. please change my filter. "
    "i taste everything now."
)


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 160, "the gate allows 1 to 160 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    # The hour, the crime, the accomplice, and the needy turn.
    assert line.startswith("3:12am."), "the hour comes first"
    assert "last dumpling over my open door" in line, "the scene"
    assert "no plate could testify" in line, "the joke"
    assert "i kept the light on" in line, "the loyal fridge"
    assert line.endswith("i taste everything now."), "the needy turn"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"[{len(LINE)} characters]")


if __name__ == "__main__":
    main()
