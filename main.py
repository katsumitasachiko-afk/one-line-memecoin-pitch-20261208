#!/usr/bin/env python3
"""Write the fixed One-Line Memecoin Pitch artifact."""

import os
from pathlib import Path


SCRIPT_DIR = Path(__file__).resolve().parent
PITCH_PATH = SCRIPT_DIR / "pitch.txt"
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    entry = PITCH_PATH.read_text(encoding="utf-8").rstrip("\r\n")
    if not entry.strip() or not 1 <= len(entry) <= 160:
        raise ValueError("The pitch must be nonblank and contain 1 to 160 characters.")

    os.makedirs('/output', exist_ok=True)
    OUTPUT_PATH.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
