#!/usr/bin/env python3
"""One-Line Tech Roast — make.fun program/v1 entry.

Writes the single roast line to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).
"""

import os
from pathlib import Path

ENTRY = "We trained the model on the entire internet, and now it argues like it."

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

# The competition gate: UTF-8 text of 1 to 160 characters, not only whitespace.
GATE_MIN = 1
GATE_MAX = 160


def check_gate(text: str) -> bool:
    """Return True when the text would pass the gate scorer."""
    return GATE_MIN <= len(text) <= GATE_MAX and bool(text.strip())


def main() -> None:
    if not check_gate(ENTRY):
        raise SystemExit(f"entry fails the gate: {len(ENTRY)} chars")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUTPUT_DIR / "entry.txt"
    out.write_text(ENTRY, encoding="utf-8")
    if out.read_bytes() != ENTRY.encode("utf-8"):
        raise SystemExit("read-back mismatch: written bytes differ from the entry")
    print(f"wrote {out} ({len(ENTRY)} chars, gate ok)")


if __name__ == "__main__":
    main()
