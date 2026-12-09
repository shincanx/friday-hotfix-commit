#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes exactly one line - the commit subject for a Friday 5 PM
production hotfix - to $MAKEFUN_OUTPUT_DIR/entry.txt.

The line names what broke and that it is fixed, in as few hard words
as possible. The wit comes from the hour itself: the deploy that broke
checkout at the end of the week gets sent home, like everyone else.
"Deploy goes home" beats "weekend saved": it personifies the broken
deploy instead of stapling a slogan onto the fix, and it stays a line
a tired engineer could actually commit at 5 PM on a Friday.
"""
import os

COMMIT_LINE = "fix: Friday 17:00 revert; checkout charges once, deploy goes home"

# The subject must carry both halves of the brief: the break (checkout
# charging wrong after the Friday deploy) and the fix (reverted at 17:00).
REQUIRED_WORDS = ("checkout", "revert")

def main():
    line = COMMIT_LINE.strip()
    assert line, "commit line must not be empty"
    assert "\n" not in line, "commit subject must be a single line"
    assert len(line) <= 100, "commit subject must fit the 100-char gate"
    assert all(w in line for w in REQUIRED_WORDS), "line must name the break and the fix"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")

if __name__ == "__main__":
    main()
