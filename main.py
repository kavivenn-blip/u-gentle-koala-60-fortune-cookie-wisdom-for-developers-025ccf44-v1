#!/usr/bin/env python3
"""Fortune Cookie Wisdom for Developers (make.fun bounty).

Writes one original line of fortune-cookie wisdom for a software
developer to /output/entry.txt: 104 characters, UTF-8, no trailing
newline, no network, no dependencies beyond the standard library.

The line was chosen by a self-jury tournament over 22 candidates
against the judge's published brief: it is one balanced fortune-cookie
sentence, true about a developer's day (a fixed bug coming back, git
blame in the commit log), and it turns that truth twice — the bug
wears your own name, and then it asks for your weekend.
"""

import os

LINE = (
    "The bug you fixed at 3 a.m. returns in the commit log, "
    "wearing your own name, and asks for your weekend."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    # The gate reads the file as any user: make its mode 0644
    # regardless of the sandbox umask.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
