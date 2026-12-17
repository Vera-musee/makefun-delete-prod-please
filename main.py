#!/usr/bin/env python3
"""Delete prod, say please: gracious damage control."""
import os
from pathlib import Path

# Politeness escalates from tea to calligraphy to gratitude.
LINE = "I deleted production by mistake, so I made tea, wrote the incident report in calligraphy, and left the backup a thank-you note."
LIMIT = 200


def main() -> None:
    assert 0 < len(LINE) <= LIMIT
    assert "\n" not in LINE and LINE == LINE.strip()
    assert LINE.endswith(".")
    target = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
