"""Explain Your Job to Grandma in One Line.

Writes one sentence (at most 25 words) explaining a modern job
so a grandma both understands it and laughs.
"""
import os
from pathlib import Path

LINE = (
    "Grandma, I'm an influencer: companies pay me to hold their soup "
    "on camera, smile, and pretend my kitchen always smells that good."
)


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
