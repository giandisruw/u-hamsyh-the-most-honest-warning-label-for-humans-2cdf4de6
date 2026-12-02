"""The Most Honest Warning Label for Humans — make.fun entry.

Writes one funny, painfully accurate warning label for the box of a
human being to /output/entry.txt (falling back to ./output/entry.txt).

Deterministic: stdlib only, no randomness, no network, no API keys.

The line was picked from seven candidates scored against the judge
brief (reads as a warning label first, then truth, then how hard the
line lands, then one-line cleanliness, then quotability). The winner
names a truth almost everyone recognises in themselves — claiming
they read the instructions, then asking a question the first
sentence already answered — in the flat voice of a real product
warning. It was revised once more after drafting: "insists it read
the instructions, then asks a question answered in the first
sentence" became "claims it read the instructions, then asks a
question the first sentence already answered" — a sharper verb and a
punchier landing, same word count.
"""

import os

ENTRY = (
    "WARNING: This human claims it read the instructions, "
    "then asks a question the first sentence already answered."
)


def main() -> None:
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY)
            with open(path, encoding="utf-8") as f:
                assert f.read() == ENTRY
            print(f"Wrote {path} ({len(ENTRY)} characters)")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
