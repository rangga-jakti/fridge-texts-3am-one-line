#!/usr/bin/env python3
"""Write one fridge text from 3:31 in the morning.

Round 1 judged the first line 342 of 4697: three turns shared the
laugh and the best joke sat in the middle. This version keeps one
turn only. The fridge stopped humming for 40 seconds, the owner
opened the door to check on it, and the needy accusation lands on
the last word.
"""

import os
from pathlib import Path

LINE = (
    "3:31am. i stopped humming for 40 seconds and you opened my door "
    "to check on me. sweet. you only visit when i sound dead."
)


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 160, "the gate allows 1 to 160 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    # The hour, the silence, the visit, and the needy turn last.
    assert line.startswith("3:31am."), "the hour comes first"
    assert "stopped humming for 40 seconds" in line, "the silence"
    assert "opened my door to check on me" in line, "the visit"
    assert ". sweet. " in line, "the dry beat before the turn"
    assert line.endswith("you only visit when i sound dead."), "the turn"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"[{len(LINE)} characters]")


if __name__ == "__main__":
    main()
