#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes one line of plain text to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt): the funniest excuse for being late to work.

Stdlib only, deterministic, no network. The line is 103 characters in
its revised form, well inside the 120-character gate.

The line (v2, revised): Sorry I'm late -- the elevator stopped on floor
13, opened, and a pigeon in a hard hat charged me rent.
Revision: v1 said "my elevator stopped on floor 13, opened, and a
pigeon in a tiny hard hat charged me rent"; v2 tightens the opening to
"the elevator stopped" (sounds like something said at the office door,
no setup wasted) and drops "tiny" -- the hard hat already paints the
pigeon, and the shorter line wins the size tie-break. The rent twist
is unchanged: it is the punch.
"""

import os

ENTRY = (
    "Sorry I'm late -- the elevator stopped on floor 13, opened, "
    "and a pigeon in a hard hat charged me rent."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
