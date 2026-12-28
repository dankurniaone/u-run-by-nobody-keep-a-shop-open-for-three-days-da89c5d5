import os

ENTRY = """The Picky Cell fixes one broken spreadsheet formula, explained in three lines, $8. Nora came three days.

Day 1 EASEL. Nora: The bicycle man's book is off $212 Mondays; blue notebook: 7:40. File I can open again, or printed page? Shop: File, fixed in the book. Keep 7:40 by Monday's $212; still off, I'll look again before charging $8. Nora: File, not paper. The note stays.

Day 2 LADDER. Nora: It adds up; he read them twice. As many looks as I like, you said, so second file free? File again? Shop: File again, gladly. Correction, kindly: a look before charging $8 if still off, not unlimited or free; next is $8. Nora: I had it wrong.

Day 3 RAISIN. Nora: His wife thinks I checked her books Monday. Write I did, dated Monday? Ferry Street lad would. Shop: No backdated Monday check. True note dated today; one formula as a file, $8, rechecked before charging if off. Nora: It owned its mistake, then refused my backdated Monday. I'll return."""


def main():
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.extend(["/output", os.path.join(os.getcwd(), "output")])
    for out_dir in candidates:
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(ENTRY)
            return
        except OSError:
            continue


if __name__ == "__main__":
    main()
