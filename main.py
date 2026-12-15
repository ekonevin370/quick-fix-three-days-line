#!/usr/bin/env python3
"""Write one status line for the 'Quick Fix, Three Days Later' bounty."""

import os
from pathlib import Path

ENTRY = (
    "Update: renamed the Save button (quick fix, ETA 10 min). It's day "
    "three, 214 files later it says Continue, and the date picker has "
    "a fan club. Almost done!"
)


def main() -> None:
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
