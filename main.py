#!/usr/bin/env python3
"""Write one lazy one-liner about a sofa, a remote, and a television."""

import os
from pathlib import Path


SETUP = "I'm so lazy that when the remote vanished into the sofa"
ESCALATION = "I learned to lip-read the news for a week"
PUNCHLINE = "instead of checking the cushion under my left thigh"


def build_line() -> str:
    """Assemble the joke as a single sentence."""
    parts = [SETUP, ESCALATION, PUNCHLINE]
    line = ", ".join(parts[:2]) + " " + parts[2] + "."
    return " ".join(line.split())


def validate(line: str) -> None:
    """Check the competition gate before writing anything."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line length {len(line)} is outside 1-200")
    if "\n" in line or "\r" in line:
        raise ValueError("line must contain exactly one line")
    if not line.endswith("."):
        raise ValueError("line must be one complete sentence")


def main() -> None:
    line = build_line()
    validate(line)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    print(f"{len(line)} chars: {line}")


if __name__ == "__main__":
    main()
