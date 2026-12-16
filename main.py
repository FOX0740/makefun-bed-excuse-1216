#!/usr/bin/env python3
"""Write one funny line: the bed's excuse for not letting you get up."""

import os
from pathlib import Path


LINE = (
    "I'm not trapping you — I spent all night pre-warming this body-shaped "
    "dent, the pillow's sworn to secrecy, and your alarm is the only one "
    "here who doesn't love you, so five more minutes."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = " ".join(LINE.split())
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
