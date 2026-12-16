#!/usr/bin/env python3
"""Write one fridge text from 3:28 in the morning.

Round 1 judged the first line 342 of 4697 and round 2 judged the
second 859 of 5163: the needy humming line had no food, no scene,
and nothing for the owner to be caught doing. This version goes
back to a concrete midnight crime everyone recognises, four thin
slices of cake cut one at a time so nobody would notice, with the
fridge as the dry witness who counted, and the funniest word last.
"""

import os
from pathlib import Path

LINE = (
    "3:28am. you cut 4 thin slices off the cake, one at a time, "
    "so nobody would notice. i counted. the cake is now basically a rumor."
)


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 160, "the gate allows 1 to 160 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    # The hour, the slices, the motive, the witness, the punchline last.
    assert line.startswith("3:28am."), "the hour comes first"
    assert "cut 4 thin slices off the cake, one at a time" in line
    assert "so nobody would notice" in line, "the motive"
    assert ". i counted. " in line, "the fridge was watching"
    assert line.endswith("the cake is now basically a rumor."), "the turn"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"[{len(LINE)} characters]")


if __name__ == "__main__":
    main()
