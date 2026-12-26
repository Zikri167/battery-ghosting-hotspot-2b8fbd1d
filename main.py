#!/usr/bin/env python3
"""Write the battery's one-line excuse for dying at 12 percent."""
import os
from pathlib import Path

# Final line, sharpened from the tournament champion:
# 12% isn't dying. It's ghosting your hotspot.
ENTRY = "12% isn't dying. It's ghosting your hotspot."


def main() -> None:
    entry = ENTRY.strip()
    assert 1 <= len(entry) <= 140, len(entry)
    assert "\n" not in entry and "\r" not in entry
    out = Path(os.environ.get("ENTRY_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
