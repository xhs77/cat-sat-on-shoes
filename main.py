#!/usr/bin/env python3
"""Write the cat-on-shoes excuse to /output/entry.txt.

Note this competition requires the line to be strictly under 160
characters, not at most 160, so the limit below is exclusive. The
excuse itself stays in entry.txt for easy review; this script only
validates the format and copies it to the expected output path.
"""
from pathlib import Path

MAX_LENGTH = 160  # exclusive upper bound for this competition


def load_line() -> str:
    """Read and validate the cat excuse from entry.txt (<160 chars)."""
    here = Path(__file__).resolve().parent
    line = (here / "entry.txt").read_text(encoding="utf-8").strip()
    assert "\n" not in line, "entry must be exactly one line"
    assert 1 <= len(line) < MAX_LENGTH, (
        f"entry must be under {MAX_LENGTH} characters, got {len(line)}"
    )
    return line


def main() -> None:
    line = load_line()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
