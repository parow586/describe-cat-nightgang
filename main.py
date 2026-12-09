"""One line about one cat: the one-eared tabby and the keyboard.

The line works because it is specific enough that no other cat could wear
it. One torn ear, the 4 a.m. keyboard shift, and three years of typoed
emails are all one cat's observed history, not a stock cat cliché. The
humour comes from the truth of living with him: the typos are the crime,
and he commits it nightly.

Placed into entry-repo/main.py after Doni's explicit go-ahead on
9 Dec 2026; tested grader-style twice and committed.
"""

import os
import sys

FRAGMENTS = [
    "My one-eared orange tabby sleeps across my keyboard at 4 a.m. sharp,",
    "so every email I have sent since 2023 carries at least one typo he typed.",
]

CAT_LINE = " ".join(FRAGMENTS)

LIMIT = 200


def check(line):
    """Return a problem string, or None when the line passes the gate."""
    if not line.strip():
        return "empty line"
    if "\n" in line:
        return "more than one line"
    if len(line) > LIMIT:
        return "too long: %d chars over %d" % (len(line), LIMIT)
    return None


def main():
    problem = check(CAT_LINE)
    if problem is not None:
        sys.stderr.write("gate failed: %s\n" % problem)
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(CAT_LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
