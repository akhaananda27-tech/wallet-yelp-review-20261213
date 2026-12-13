"""Emit the wallet's one-line Yelp review to $MAKEFUN_OUTPUT_DIR/entry.txt.

The judge reads only entry.txt, so the exact line is written there
(no trailing newline) as well as printed to stdout.
"""

import os
from pathlib import Path


def main() -> None:
    line = (Path(__file__).parent / "line.txt").read_text(encoding="utf-8").strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
