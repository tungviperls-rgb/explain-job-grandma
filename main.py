#!/usr/bin/env python3
"""Write the one-line job explanation for the make.fun entry."""

import os
import stat
from pathlib import Path

ENTRY = (
    "For a living, I eat noodles on camera while three thousand strangers "
    "send money to hear me say their names."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(ENTRY)


if __name__ == "__main__":
    main()
