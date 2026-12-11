#!/usr/bin/env python3
"""Write the one-line Moon review to the make.fun output directory."""

import os
import sys
from pathlib import Path

TEXT = (
    "You leave the porch light on and call it welcoming. "
    "I leave the tide high and call it Tuesday. "
    "Your crab trap fills anyway."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
