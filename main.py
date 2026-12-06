#!/usr/bin/env python3
"""One Line, One Excuse — writes a single funny excuse sentence to /output/entry.txt.

Pure standard library. The line is one sentence, at most 200 characters,
giving an excuse for why a game studio delayed its biggest game yet again.
"""

import os
import stat

LINE = (
    "Our biggest game is delayed because the NPCs unionized and now demand "
    "hazard pay every time a player reloads a save to kill them again."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert LINE.count("\n") == 0, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
