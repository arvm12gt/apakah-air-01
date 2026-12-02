#!/usr/bin/env python3
"""Apakah semua air sama? — make.fun entry (program/v1).

Writes one Indonesian line to /output/entry.txt answering whether
all water is the same, and why. Deterministic: no randomness, no
network, no input files — the same line on every run.
"""

from pathlib import Path

LINE = (
    "Tidak: H2O-nya sama, tapi air keran Rp10 seliter kalah dari "
    "Aqua Rp5.000 \u2014 yang mahal cuma botolnya."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Gate self-check, mirroring the sealed scorer: UTF-8 text of
    # 1 to 140 characters, a single line, not only white space.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert "\n" not in LINE and LINE.strip(), "line must be one non-blank line"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
