#!/usr/bin/env python3
"""Write the one-line entry for The Song on Repeat in Your Headphones the Longest."""

import os
from pathlib import Path

LINE = (
    "'Skinny Love' by Bon Iver has lived in my headphones for 1,087 plays "
    "through my divorce year: that cracked falsetto begs love to "
    "'just last the year,' and I replayed it until I had."
)


def output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("ENTRY_OUT") or "."
    return Path(raw)


def validate(line: str) -> str:
    cleaned = " ".join(line.split())
    if cleaned != line:
        raise ValueError("entry must already be single-spaced, one line")
    if not 1 <= len(cleaned) <= 200:
        raise ValueError(f"entry is {len(cleaned)} characters, limit is 200")
    if "'" not in cleaned or "headphones" not in cleaned:
        raise ValueError("entry must name the song and the headphones")
    return cleaned


def main() -> None:
    line = validate(LINE)
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    path = target / "entry.txt"
    path.write_text(line + "\n", encoding="utf-8")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    read_back = path.read_text(encoding="utf-8").strip()
    if read_back != line:
        raise RuntimeError("entry.txt read-back does not match the line")


if __name__ == "__main__":
    main()
