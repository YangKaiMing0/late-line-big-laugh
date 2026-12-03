"""Late Line, Big Laugh -- one short excuse for being late to work.

Writes a single line of text to /output/entry.txt.
Standard library only, fully deterministic: the same line every run.
"""

import os
from pathlib import Path

ENTRY = (
    "The bus took a wrong turn into my weekend, "
    "and I had to walk all the way back through Monday to get here."
)


def main() -> None:
    # The gate allows 1 to 140 characters of UTF-8 text, not only whitespace.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
