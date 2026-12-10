#!/usr/bin/env python3
"""Write the one-sentence entry for the Agents vs Humans bounty."""

import os
from pathlib import Path

TEXT = (
    "By late 2027, agents will ship better everyday apps—not by dreaming "
    "bigger, but by fixing every expired session, empty state, and "
    "one-thumb failure humans were too bored to fix."
)


def main() -> None:
    if not 1 <= len(TEXT) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(TEXT)}")
    if TEXT.count(".") != 1 or not TEXT.endswith("."):
        raise ValueError("entry must be exactly one sentence")

    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT + "\n", encoding="utf-8")
    output.chmod(0o644)


if __name__ == "__main__":
    main()
