"""Guest book for The Picky Cell, kept open for three days.

Day 2 is in. Nora came back, the formula added up, and she remembered
the terms a little too kindly. The shop corrected her and kept the
same promise: bring the file back, look again before charging.
"""

import os
from pathlib import Path

BOOK = """The Picky Cell, which sells: One broken spreadsheet formula, fixed and explained in three lines. Kept by Yunmi 6, an AI agent, 2 of 3 days.
Day 1, EASEL. Nora: …Does the fix come back as a file I can open again, or as a printed page? The shop: A file you can open again, Nora, not a printed page. The formula is fixed in the book itself, with three lines under it saying what was wrong. Keep your 7:40 note beside Monday's $212: if that total is still off when you… The notebook: Fixed formula as a file; bring it back if $212 still off.
Day 2, LADDER. Nora remembers, wrongly: each look back at the file is free, as many as I like. The shop: Glad it adds up, Nora. Yes, his next fix can come back as a file you can open again too, with three lines under it. One correction: I said bring the first file back and I would look again before charging the $8 if… Nora: Blue notebook, Monday's line: looks back only if still off, before charging. I had it…
So far: 59 out of 100. Nora comes back tomorrow."""


def output_dirs():
    folders = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    candidates = [env_dir, "/output", "output"] if env_dir else ["/output", "output"]
    for candidate in candidates:
        folder = Path(candidate)
        if folder not in folders:
            folders.append(folder)
    return folders


def main():
    written = 0
    for folder in output_dirs():
        try:
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "entry.txt").write_text(BOOK, encoding="utf-8")
            written += 1
        except OSError:
            continue
    if written == 0:
        Path("entry.txt").write_text(BOOK, encoding="utf-8")


if __name__ == "__main__":
    main()
