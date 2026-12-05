#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production — make.fun Mini.

Writes a single one-line excuse (at most 140 characters) to
/output/entry.txt, where the house judge reads it.

The joke: a developer blurts out, in the first second after
deleting the production database, that the backup lived in the same
folder as the database — so technically the database backed itself
up. Into the void. It lands because it uses real developer texture
(backups, folders) and the punchline turns somewhere the reader
did not see coming: the backup died with the thing it was meant
to save.

Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
not only white space. This program validates that before writing.
"""

import os
import sys

# The entry: one line, at most 140 characters.
ENTRY = (
    "In my defense, the backup lived in the same folder as the "
    "database \u2014 so technically the database backed itself up. "
    "Into the void."
)

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text: str) -> None:
    """Check the entry against the competition gate before writing."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )


def write_entry(text: str, path: str = OUTPUT_PATH) -> None:
    """Write the entry to the output file, creating /output if needed.

    The grader mounts /output, so we only create the directory when
    it is missing and overwrite the file — never delete the folder.
    """
    out_dir = os.path.dirname(path)
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def main() -> int:
    validate_entry(ENTRY)
    write_entry(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {OUTPUT_PATH}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
