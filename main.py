# SPDX-License-Identifier: 0BSD
"""Write one funny, realistic 2030 prediction to entry.txt."""

import os
from pathlib import Path

LINE = (
    "In 2030, Grandma video-chats her Lisbon pen pal through translation "
    "earbuds, but still talks slow and loud, just in case they're only "
    "being polite."
)


def main() -> None:
    # The joke lands on the last clause: flawless tech, unchanged Grandma.
    # Guard the contest cap here so an edited line can never slip over it.
    assert 1 <= len(LINE) <= 160, "entry line must be 1-160 characters"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
