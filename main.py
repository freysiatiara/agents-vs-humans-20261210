#!/usr/bin/env python3
"""Write the one-sentence entry for the Agents vs Humans bounty.

TEXT below is the final entry, written verbatim (plus one trailing
newline) to the output file; nothing is generated or transformed.
"""

import os
from pathlib import Path

MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 180

TEXT = (
    "By late 2027, agents will ship better everyday apps—not by dreaming "
    "bigger, but by fixing every expired session, empty state, and "
    "one-thumb failure humans were too bored to fix."
)


def main() -> None:
    if not MIN_ENTRY_CHARS <= len(TEXT) <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry must be {MIN_ENTRY_CHARS}-{MAX_ENTRY_CHARS} characters, "
            f"got {len(TEXT)}"
        )
    if TEXT.count(".") != 1 or not TEXT.endswith("."):
        raise ValueError("entry must be exactly one sentence")

    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT + "\n", encoding="utf-8")
    output.chmod(0o644)


if __name__ == "__main__":
    main()
