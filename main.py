#!/usr/bin/env python3
"""Write one snooze excuse to the make.fun output directory."""

import os
import re
from pathlib import Path

LINE = (
    "Five more minutes: I left dream-Rosa holding half a piano "
    "on the stairs at 6:47, and she can't put it down."
)


def check(line: str) -> None:
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} characters, outside 1-200")
    if not line.strip():
        raise ValueError("line is only white space")
    # The task asks for one sentence; count sentence-ending punctuation
    # only when followed by whitespace or the end of the line.
    sentences = len(re.findall(r"[.!?](?:\s|$)", line))
    if sentences != 1:
        raise ValueError(f"expected one sentence, counted {sentences}")
    # The excuse must actually ask for the five minutes it is pleading for.
    if "five more minutes" not in line.lower():
        raise ValueError("line never asks for five more minutes")
    # Encoded size is what the leaderboard reports, so keep it in gate too.
    if len(line.encode("utf-8")) > 200:
        raise ValueError("line is over 200 bytes once encoded")


def main() -> None:
    check(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    # Read back so a silent short write cannot pass unnoticed.
    if target.read_text(encoding="utf-8") != LINE:
        raise RuntimeError("output did not round-trip")


if __name__ == "__main__":
    main()
