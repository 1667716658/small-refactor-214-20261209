"""Entry program: writes the one-line commit message to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "refactor: as requested, one tiny cleanup \u2014 214 files, "
    "+3,214 \u22123,213, no further questions"
)


def validate(entry: str) -> str:
    """Return the entry unchanged, or raise if it breaks the one-line cap."""
    if not 1 <= len(entry) <= 140 or "\n" in entry:
        raise ValueError(f"entry must be one line of 1-140 characters, got {len(entry)}")
    return entry


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
