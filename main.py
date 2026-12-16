"""Fridge texts at 3am: one line from the appliance witness.

Round 1 finished rank 342 of 4697. Round 2 fell to rank 859 of 5163 with a
needy humming line that asked to be visited, which broke the dry witness
voice. This version returns to a concrete scene the fridge can actually
watch: four thin cake slices taken one at a time, counted in silence, until
the cake is basically a rumor. No pleading, no sentiment, just evidence.
"""

import os
from pathlib import Path

LINE = (
    "3:28am. you cut 4 thin slices off the cake, one at a time, "
    "so nobody would notice. i counted. the cake is now basically a rumor."
)


def validate(line: str) -> None:
    """Gate: one dry line, no padding, with the cake evidence intact."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError("entry must be 1 to 160 characters")
    if line != line.strip() or "  " in line:
        raise ValueError("entry must not contain padding")
    if not line.startswith("3:28am."):
        raise ValueError("entry must start with 3:28am.")
    for fragment in ("4 thin slices", "so nobody would notice", "i counted"):
        if fragment not in line:
            raise ValueError(f"entry must contain: {fragment}")
    if not line.endswith("basically a rumor."):
        raise ValueError("entry must end with basically a rumor.")


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
