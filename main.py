"""The 3 A.M. Refactor Commit Message, in One Line.

Writes a single commit message -- the line an AI agent leaves after a
refactor nobody asked for at 3 a.m. -- to /output/entry.txt.
"""

import os

ENTRY_TEXT = (
    "refactor(3am): replaced the twelve-step pipeline with one function "
    "that does all twelve steps, remembers none of them, and has never "
    "been happier"
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # Only ever create the directory if it is missing; never delete or
    # recreate it, the grader owns it and cannot bring it back.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
