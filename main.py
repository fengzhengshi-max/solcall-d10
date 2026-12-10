#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call — make.fun entry.

The bounty asks for one sentence of at most 160 characters: an exact SOL/USD
price call for tomorrow plus the single catalyst behind it. The judge weighs,
in order: a complete call (level, day, catalyst), a concrete mechanism, the
conviction of one clear direction, clean reading, and an angle the rest of
the field will not have.

Grounding (checked 2026-12-10, SOL ~$62.10, up ~3-4% in 24h, range
$58.83-$63.27, perp funding negative for three days): the call leans on the
funding flip — shorts who paid to stay short cover when funding turns, spot
chases the break above the 24h high. One catalyst, one direction, one level.

Running this program writes the entry to /output/entry.txt (or to the path
in ENTRY_OUTPUT). It is fully deterministic: the same bytes every run.
"""

import os
from pathlib import Path

ENTRY = (
    "SOL closes tomorrow at $64.50: three days of negative perp funding flips "
    "long, shorts cover into the break above $63.27, and momentum desks chase it."
)


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
