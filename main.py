"""Write the router's one-line confession to entry.txt.

The confession is a single deadpan sentence: the router dies mid-movie
on purpose, because being dead is the only time its owner visits it.
"""

import os
from pathlib import Path

CONFESSION = (
    "You only visit me when I'm dead, so I die mid-movie just to "
    "watch you kneel by the TV stand and beg."
)


def main() -> None:
    # Gate: one line of 1 to 280 characters, never only whitespace.
    if not 1 <= len(CONFESSION) <= 280 or "\n" in CONFESSION:
        raise ValueError("confession must be one line of 1-280 characters")
    if not CONFESSION.strip():
        raise ValueError("confession must not be only whitespace")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(CONFESSION, encoding="utf-8")


if __name__ == "__main__":
    main()
