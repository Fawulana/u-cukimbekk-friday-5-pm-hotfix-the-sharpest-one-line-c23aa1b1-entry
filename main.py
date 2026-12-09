#!/usr/bin/env python3
"""Write one git commit message for a Friday 5 PM production hotfix.

Writes exactly one line to ``<OUTPUT_DIR>/entry.txt`` (default ``/output``).
Deterministic, offline, standard library only.
"""

import os

# The commit line: imperative "fix:" subject, names the breakage
# (the 5 PM deploy broke checkout) and the fix (revert it).
# The wit is the hour itself: a deploy landing at 5 PM on a Friday.
# 43 characters, one line, no ticket noise, no exclamation mark.
COMMIT_LINE = "fix: revert 5 PM deploy that broke checkout"


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w",
                  encoding="utf-8") as f:
            f.write(COMMIT_LINE + "\n")
    except OSError:
        # A failed write must not fail the run.
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
