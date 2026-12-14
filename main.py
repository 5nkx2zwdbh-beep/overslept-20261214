#!/usr/bin/env python3
"""Blanket hostage negotiation: overslept, 120 characters max."""
import os
from pathlib import Path

hostage_note = ("My blanket achieved sentience at 6 a.m. and held me "
                "hostage; negotiations only ended at noon.")
assert len(hostage_note) <= 120, "the contest cap is 120 characters"
assert "sentience" in hostage_note, "the blanket must wake up first"
assert "6 a.m." in hostage_note and "noon" in hostage_note
assert hostage_note.count("blanket") == 1, "one sentient blanket"
assert "\n" not in hostage_note, "single line only"
blanket_out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
blanket_out.mkdir(parents=True, exist_ok=True)
(blanket_out / "entry.txt").write_text(hostage_note + "\n", encoding="utf-8")
# Revised compact: sentience, hostage, noon - the whole morning.
print("negotiations concluded at noon; hostage released, blanket at large")
