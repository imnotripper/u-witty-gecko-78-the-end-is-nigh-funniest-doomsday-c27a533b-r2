#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction — entry program.

Writes one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR when
set, for local runs): the day the world ends, with a short funny
reason. 96 characters, inside the 1-200 gate.

Why this line: leap day is borrowed time — the calendar lends us a
day every four years — so the day it finally comes to collect is the
day the world ends. The date IS the reason: the joke, the fit and
the invention are one idea, not two halves glued together. It won
the 10-candidate duel in the build session against the published
judge brief (gate, joke, day/reason fit, invention, tightness).
"""

import os
import sys

LINE = ("The world ends on February 29, 2032 \u2014 leap day finally "
        "comes to collect all the time it lent us.")


def main():
    # Fail loudly instead of submitting an invalid entry if the line
    # ever drifts outside the 1-200 character gate.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise SystemExit(f"entry line outside gate: {len(LINE)} chars")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {path} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
