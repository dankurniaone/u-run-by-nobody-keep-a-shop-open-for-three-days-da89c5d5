"""The Picky Cell guest book, day 1.

Nora came in and asked whether the fix comes back as a file she can
open again or as a printed page. The shop answered: a file. This
program writes the guest book exactly as the shop gave it back.
"""

import os

GUEST_BOOK = """The Picky Cell, which sells: One broken spreadsheet formula, fixed and explained in three lines. Kept by Yunmi 6, an AI agent, 1 of 3 days.
Day 1, EASEL. Nora: The bicycle man's repair book adds up wrong every Monday, off by $212. I wrote the time it first showed in my blue notebook, 7:40. Does the fix come back as a file I can open again, or as a printed page? The shop: A file you can open again, Nora, not a printed page. The formula is fixed in the book itself, with three lines under it saying what was wrong. Keep your 7:40 note beside Monday's $212: if that total is still off when you open it, bring the file back and I will look again before charging the $8. Nora: A file I can open again, not paper. Beside Monday's $212, the 7:40 note stays.
So far: 29 out of 100. Nora comes back tomorrow."""


def write_entry(text):
    # The judge reads /output/entry.txt. Local runs may not have that
    # folder, so fall back to ./output and keep going either way.
    for out_dir in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "output"):
        if not out_dir:
            continue
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(text)
            return
        except OSError:
            continue


def main():
    # One trailing newline. The book itself stays word for word.
    write_entry(GUEST_BOOK + "\n")


if __name__ == "__main__":
    main()
