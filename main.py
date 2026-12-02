"""One Pack, One Seriously Upgraded Bowl — a one-line entry for make.fun.

One pack, one egg, chili oil and a slice of cheese: this is no longer
instant noodles, this is a noodle that went to finishing school.
"""

import os
from pathlib import Path

LINE = "One pack, one egg, chili oil, and a slice of cheese — this is no longer instant noodles, this is a noodle that went to finishing school."

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    """Write the single line to entry.txt for the sealed scorer."""
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be exactly one line")
    if not LINE.strip():
        raise ValueError("LINE must not be empty")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = OUTPUT_DIR / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote one line to {target}")


if __name__ == "__main__":
    main()
