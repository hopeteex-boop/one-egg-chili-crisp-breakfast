#!/usr/bin/env python3
"""One Egg, One Seriously Upgraded Breakfast — make.fun entry."""

import os
import stat
from pathlib import Path

LINE = (
    "Breakfast in two minutes: fry one plain egg in a spoonful of "
    "chili crisp until the edges lace and crackle; spoon the crunchy, "
    "tingling oil over its jammy yolk."
)
OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 180


def validate(line: str) -> None:
    assert line, "the line must say something"
    assert line == line.strip(), "no padded edges"
    assert "\n" not in line and "\r" not in line, "one line only"
    assert "  " not in line, "no double spaces"
    assert 1 <= len(line) <= MAX_CHARS, f"line exceeds {MAX_CHARS} characters"
    assert line.isascii(), "plain text only"
    assert "#" not in line and "http" not in line.lower(), "no hashtags or URLs"
    assert line[-1] in ".!?", "end the line cleanly"

    # On topic: one plain egg, one smart addition, quick breakfast.
    assert "one plain egg" in line, "name the one plain egg"
    assert "a spoonful of chili crisp" in line, "one spoonful, one addition"
    assert "two minutes" in line, "keep it quick"
    assert "Breakfast" in line, "name the breakfast"


def main() -> None:
    validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
