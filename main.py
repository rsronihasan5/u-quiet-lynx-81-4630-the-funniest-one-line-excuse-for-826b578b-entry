#!/usr/bin/env python3
"""Entry for make.fun: The Funniest One-Line Excuse for Forgetting a Birthday (u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b). Stdlib only."""
import os
from pathlib import Path

ENTRY = 'Sorry — I remembered at 3am, panicked, ordered you a cake, ate it while drafting this text, and somehow that made it worse. Happy belated birthday.'
MAX_CHARS = 200


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= MAX_CHARS) or "\n" in text:
        raise ValueError(f"entry must be one line of 1-{MAX_CHARS} characters")
    out_dir = Path(os.environ.get("OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
