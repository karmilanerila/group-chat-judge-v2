"""Group Chat Judge V2 — writes one group-chat name to /output/entry.txt.

The entry is a single line (47 chars): the judge itself renames the chat
to mock the author, then leaves — the verdict is the rename.
No network, no dependencies beyond the standard library.
"""

import os

TEXT = "The Judge Renamed This Chat 'Nice Try' and Left"


def validated(text):
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > 140:
        raise ValueError("entry must be at most 140 characters")
    return text


def main():
    entry = validated(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(entry.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
