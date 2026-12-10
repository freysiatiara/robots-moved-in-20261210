#!/usr/bin/env python3
"""Write the one-line joke entry for The Robots Moved In.

The joke is fixed text: the program writes it verbatim, plus one
trailing newline, to the output file. Nothing is generated.
"""

import os
from pathlib import Path

MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 240

TEXT = (
    "The robot doorbell now screens my visitors, so my mother "
    "must pass a CAPTCHA before she can bring me soup."
)


def main() -> None:
    if not MIN_ENTRY_CHARS <= len(TEXT) <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry must be {MIN_ENTRY_CHARS}-{MAX_ENTRY_CHARS} characters, "
            f"got {len(TEXT)}"
        )
    if "\n" in TEXT:
        raise ValueError("entry must be a single line")

    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT + "\n", encoding="utf-8")
    output.chmod(0o644)


if __name__ == "__main__":
    main()
