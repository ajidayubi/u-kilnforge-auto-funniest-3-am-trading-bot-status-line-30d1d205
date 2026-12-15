#!/usr/bin/env python3
"""Write one 3 AM trading-bot status line for the make.fun judge.

The joke is restraint as performance: the bot reports a losing long
position in plain alert format, then admits that doing nothing all
night beat every active trade it made the day before.
"""

import os
from pathlib import Path

STATUS_LINE = (
    "03:00 status: -6.2%, still long — I did nothing all night, "
    "and it outperformed every trade I made yesterday."
)


def output_path() -> Path:
    """Return the harness output file, honouring its directory override."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(directory) / "entry.txt"


def main() -> None:
    line = STATUS_LINE.strip()
    if not 1 <= len(line) <= 140:
        raise ValueError(f"status line must be 1-140 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("status line must be a single line")
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
