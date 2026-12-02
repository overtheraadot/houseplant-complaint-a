#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line — make.fun entry (account A).

Writes the single text a thirsty houseplant sends its owner after a week
without water to $MAKEFUN_OUTPUT_DIR/entry.txt.

Run:
    MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
    cat /tmp/out/entry.txt

The line was picked from five drafts by pairwise comparison against the
judge's brief (plant's own voice first, then a real laugh, then originality,
then plant character, then a tight line with its strongest word last):

1. "Day seven. My leaves are filing for emancipation and the soil has
   started a support group." — funny, but it ends on the weak word "group"
   and spends its second clause on a second joke.
2. "Seven days, no water, and my leaves are writing their wills
   in dust." — PICKED: deadpan, no set-up, leaves and dust carry the
   neglect, and it lands on "dust". Revised from "have started writing"
   to "are writing": the present tense reads like a text sent right now,
   and it drops two slack words.
3. "You watered the succulent once and now I'm the one auditioning for a
   desert documentary." — the punchline is good, but the first clause is
   set-up and it borrows another plant to make its point.
4. "The fern next door got watered twice. Twice. I'm over here turning
   into a bookmark." — "turning into a bookmark" is a fresh image, but the
   opening is set-up the line does not need.
5. "I counted: six sunsets, zero water, one owner who talks to me but
   never listens." — a sharp accusation, but it shows no leaves, soil or
   thirst, so the plant's character is thinner than the winner's.
"""

import os
import sys

MAX_CHARS = 140
MAX_WORDS = 20
TERMINAL_PUNCTUATION = ".!?"

CANDIDATES = (
    "Day seven. My leaves are filing for emancipation and the soil has started a support group.",
    "Seven days, no water, and my leaves are writing their wills in dust.",
    "You watered the succulent once and now I'm the one auditioning for a desert documentary.",
    "The fern next door got watered twice. Twice. I'm over here turning into a bookmark.",
    "I counted: six sunsets, zero water, one owner who talks to me but never listens.",
)

LINE = CANDIDATES[1]


def validate(line):
    """Check the kit gate: 1-140 chars, at most 20 words, single line, not
    blank, printable, ending in terminal punctuation. Returns a list of
    problems (empty = ok)."""
    problems = []
    if not isinstance(line, str):
        return ["line is not a string"]
    if not line.strip():
        problems.append("line is blank")
    if line != line.strip():
        problems.append("line has leading or trailing whitespace")
    if len(line) > MAX_CHARS:
        problems.append(f"line is {len(line)} chars, over the {MAX_CHARS} limit")
    if len(line.split()) > MAX_WORDS:
        problems.append(f"line is {len(line.split())} words, over the {MAX_WORDS} limit")
    if "\n" in line or "\r" in line:
        problems.append("line must be a single line")
    if not line.isprintable():
        problems.append("line contains non-printable characters")
    if line and line[-1] not in TERMINAL_PUNCTUATION:
        problems.append("line must end in terminal punctuation")
    return problems


def write_entry():
    """Validate the line and write it to $MAKEFUN_OUTPUT_DIR/entry.txt."""
    line = LINE
    problems = validate(line)
    if problems:
        for problem in problems:
            print(f"invalid: {problem}", file=sys.stderr)
        raise SystemExit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars ({len(line.split())} words) to {path}")
    return path


if __name__ == "__main__":
    write_entry()
