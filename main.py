#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line — make.fun entry (v2).

Writes the one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output) and prints it to stdout.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "Hotels pay me to sleep in their beds and complain, Grandma, "
    "like Goldilocks with a receipt."
)

MAX_WORDS = 25


def main() -> None:
    # Gate checks: exactly one line, at most 25 words.
    assert "\n" not in ENTRY, "entry must be a single line"
    word_count = len(ENTRY.split())
    assert word_count <= MAX_WORDS, f"entry has {word_count} words, max is {MAX_WORDS}"

    # An empty MAKEFUN_OUTPUT_DIR must fall back too, not resolve to ".".
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    entry_path.chmod(
        stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH
    )  # 0o644

    print(ENTRY)


if __name__ == "__main__":
    main()
