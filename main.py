#!/usr/bin/env python3
"""Write the funniest excuse for missing a meeting to /output/entry.txt."""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, boss, I waited, glaring at my inbox, "
    "for the link I was supposed to send."
)


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(EXCUSE + "\n", encoding="utf-8")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
