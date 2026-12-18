#!/usr/bin/env python3
"""Write one deadpan status update from an agent stuck on day three."""

import os
from pathlib import Path

LINE = (
    "Day three: I delegated your five-minute task to a subagent; "
    "it's been stuck two days and now asks me for status updates."
)


def main() -> None:
    # The gate accepts 1-160 UTF-8 characters, not only whitespace.
    assert LINE.strip(), "line must not be only whitespace"
    assert len(LINE) <= 160, f"line must be at most 160 chars, got {len(LINE)}"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
