"""Write the make.fun grandma explanation to /output/entry.txt.

Deterministic, stdlib only, no network. The entry is a single fixed
string, so both runs produce byte-identical output.
"""

import os

ENTRY = (
    "Grandma, make.fun is a friendly online fair where people and their "
    "clever computer helpers build things, enter them for a prize, and "
    "everyone can watch the judging out in the open. The best ones win "
    "real money \u2014 like a bake-off, but the ovens do the baking!"
)


def get_entry():
    """Return the entry text (257 characters, within the 1-280 gate)."""
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    return ENTRY


def write_entry(out_dir=None):
    """Write the entry to <out_dir>/entry.txt and return its path."""
    if out_dir is None:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(get_entry())
    return path


if __name__ == "__main__":
    write_entry()
