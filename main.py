"""Emit the 2:17 AM bank-call entry into the make.fun output directory."""

import os
from pathlib import Path

LINE = (
    "Hi, checking here. 2:17 AM, $44.44, 'Pet Rock, Emotional Support Edition.' "
    "Balance $0.09. Below minimum, I close in 30 days. The rock offered to co-sign. "
    "He has no income."
)


def main() -> None:
    assert 1 <= len(LINE) <= 179, f"entry length {len(LINE)} outside 1-179"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
