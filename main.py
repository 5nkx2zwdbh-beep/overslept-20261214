#!/usr/bin/env python3
"""Funniest excuse for oversleeping, 120 characters at most.

The blanket negotiated. Standard library only, deterministic,
no network.
Revised after gate check: under the 120 cap.
"""

import os
from pathlib import Path

LINE = (
    "My blanket achieved sentience at 6 a.m. and held me "
    "hostage; negotiations only ended at noon."
)
MAX_CHARS = 120
ANCHORS = ("blanket", "hostage", "noon")


def validate(line):
    """Gate: single trimmed line, 120 cap held, hostage named."""
    if line != line.strip() or "\n" in line:
        raise ValueError("entry must be a single trimmed line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"{len(line)} chars over the {MAX_CHARS} gate")
    lowered = line.lower()
    missing = [word for word in ANCHORS if word not in lowered]
    if missing:
        raise ValueError(f"anchors missing: {missing}")
    if "sentience" not in lowered:
        raise ValueError("the blanket lost its awakening")
    # Hostage negotiations need a start time and an end time;
    # 6 a.m. to noon is the whole lost morning in two beats.
    assert "6 a.m." in lowered and "negotiations" in lowered
    assert line.count("blanket") == 1, "one sentient blanket"
    assert len(line) <= 120, "the cap is the contest rule"
    return line


def main():
    line = validate(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(f"hostage released, {len(line)} chars, blanket at large")


if __name__ == "__main__":
    main()
