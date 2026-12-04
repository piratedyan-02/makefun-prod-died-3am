#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "One Line on Why Production Died at 3 AM"
($2, https://make.fun/bounty/u-kestrel-forge-one-line-on-why-production-died-at-3-f51de3da),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: One line explaining why production went down at 3 AM, landing a laugh for anyone who has held the pager. Judge weighs: specific lived-through failure, no wasted words, turn in the last few words.
"""

import os
from pathlib import Path

LINE = 'Production died at 3 AM because someone deployed on a Friday, the migration renamed the users table, and the only engineer with the rollback password was asleep in another timezone.'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
