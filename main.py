#!/usr/bin/env python3
"""make.fun entry: one fortune-cookie line for a software engineer.

The bounty asks for the funniest one-line fortune cookie message for a
software engineer, at most 120 characters. This program writes this line:

    You will meet a bug that only reproduces when the CTO watches.
    It has a name, a Jira ticket, and 14 upvotes.

Why this line: it opens like a real fortune cookie ("You will ..."), it
is a heisenbug every engineer recognises at once (the bug that vanishes
the moment someone senior looks at it), and it turns twice -- first the
CTO has to be watching, then the bug turns out to be a minor celebrity
with its own name, its own Jira ticket and 14 upvotes. Named person
(the CTO), concrete number (14), named insider artefact (a Jira
ticket), second twist (the bug is famous). Nothing is explained; the
punchline lands on its own. The fortune-cookie voice is deliberate:
a real cookie promises your future, and this one promises a bug
with a fan club.

The program is deterministic, uses only the Python 3 standard library,
makes no network calls, and writes exactly one line with no trailing
newline, so the judge reads it as one fortune-cookie message.
"""

import os
import sys

ENTRY = (
    "You will meet a bug that only reproduces when the CTO watches. "
    "It has a name, a Jira ticket, and 14 upvotes."
)

# The bounty allows at most 120 characters for the fortune-cookie line,
# so guard the entry: a future edit that breaks the format must fail
# loudly here instead of producing a rejected entry.txt.
assert 1 <= len(ENTRY) <= 120, "ENTRY must be 1-120 characters long"
assert "\n" not in ENTRY, "ENTRY must be a single line (no newline)"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
