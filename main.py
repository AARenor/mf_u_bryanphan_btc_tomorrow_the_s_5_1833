#!/usr/bin/env python3
"""Write the make.fun entry text to the requested output directory."""

import os
import sys
from pathlib import Path

TEXT = "The 8:30 CPI page reads 2.6%, not 2.7%, and BTC closes Dec 11 at $104,300, above $100k, with the old forecast still pinned to the monitor."


def main() -> None:
    assert 1 <= len(TEXT) <= 280, "entry text must be between 1 and 280 characters"
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        target = os.environ["MAKEFUN_OUTPUT_DIR"]
    else:
        target = os.environ.get("OUTPUT_DIR", "/output")
    output_dir = Path(target)
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
