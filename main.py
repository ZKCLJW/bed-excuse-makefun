#!/usr/bin/env python3
"""Write the bed's one-line excuse to the make.fun output file."""

import os
from pathlib import Path


EXCUSE = (
    "In my defense, at 2:13 a.m. you whispered 'never let me leave,' "
    "the pillow recorded it, and the fitted sheet has been "
    "blackmailing us both ever since."
)


def check_excuse(text: str) -> None:
    """Reject anything the sealed scorer would not accept as one line."""
    if not 1 <= len(text) <= 280:
        raise ValueError(f"excuse must be 1-280 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("excuse must not be only whitespace")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("excuse must be a single line")
    if text != text.strip():
        raise ValueError("excuse must not have leading or trailing space")
    text.encode("utf-8")  # the scorer requires valid UTF-8 text
    if "http://" in text or "https://" in text:
        raise ValueError("excuse must not contain a link")


def output_path() -> Path:
    """Use the harness-provided directory, else the sandbox default."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    directory = Path(configured) if configured else Path("/output")
    return directory / "entry.txt"


def main() -> None:
    check_excuse(EXCUSE)
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(EXCUSE + "\n", encoding="utf-8")
    print(f"wrote {len(EXCUSE)} characters to {destination}")


if __name__ == "__main__":
    main()
