#!/usr/bin/env python3
"""delete-prod-please — one-line entry."""
import os
from pathlib import Path
# Politeness escalates: tea, calligraphy, gratitude to the backup.
LINE = 'I deleted production by mistake, so I made tea, wrote the incident report in calligraphy, and left the backup a thank-you note.'
assert 0 < len(LINE) <= 200 and "\n" not in LINE
assert LINE == LINE.strip()
out = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
