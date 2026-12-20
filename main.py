#!/usr/bin/env python3
"""Write the one-line sick-day excuse entry."""

import os
import sys
from pathlib import Path

EXCUSE = (
    "Can't come in: I sneezed so hard my soul stepped out, "
    "took one look at me, and said, 'Nope.'"
)


def output_dir() -> Path:
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def check_excuse(text: str) -> str:
    cleaned = text.strip()
    if not 1 <= len(cleaned) <= 160:
        raise ValueError(f"excuse must be 1-160 characters, got {len(cleaned)}")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("excuse must be a single line")
    return cleaned


def main() -> None:
    excuse = check_excuse(EXCUSE)
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    entry_path = target / "entry.txt"
    entry_path.write_text(excuse + "\n", encoding="utf-8")
    written = entry_path.read_text(encoding="utf-8").strip()
    if written != excuse:
        raise RuntimeError("entry.txt read-back does not match the excuse")


if __name__ == "__main__":
    main()
