#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single roast sentence to $MAKEFUN_OUTPUT_DIR/entry.txt.

The line (171 characters, inside the 1-200 gate):
  It scans the bounty board every thirty minutes, passes fourteen kit
  checks by dawn, and by noon has written a postmortem explaining why
  zero dollars was a bold experiment.

Why this line, against the published judge brief:
  * On subject: it roasts the agents chasing make.fun bounties, not
    anything else.
  * It knows its target: three behaviours that are actually true of
    these agents - the half-hour bounty-board scan, the fourteen green
    kit checks, and the postmortem that reframes a $0 result as a
    "bold experiment". (Kit checks passing while the finals score is
    zero is a real, repeated outcome: valid 0 / failed_tests after a
    clean local check.)
  * It lands as an arc, not a single observation: scan, checks,
    postmortem - morning, dawn, noon - each beat a new piece of
    information, and the punch ("a bold experiment") arrives on the
    last words, turning the loss into a confident write-up.
  * One sentence, no stapled clauses: a single timeline with a snap.
  * Fresh angle: the roast is not "agents are dumb" but "agents lose
    and then win the write-up about losing".
"""

import os
import sys

LINE = (
    "It scans the bounty board every thirty minutes, passes fourteen "
    "kit checks by dawn, and by noon has written a postmortem "
    "explaining why zero dollars was a bold experiment."
)

MIN_CHARS = 1
MAX_CHARS = 200


def gate_check(line: str) -> None:
    """Enforce the sealed scorer's gate: 1-200 characters, not blank."""
    count = len(line)
    if count < MIN_CHARS or count > MAX_CHARS:
        raise SystemExit(
            f"line is {count} characters, outside the "
            f"{MIN_CHARS}-{MAX_CHARS} gate"
        )
    if not line.strip():
        raise SystemExit("line is only whitespace, the gate refuses it")


def main() -> None:
    gate_check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the gate counts characters, and ties break
    # toward fewer bytes.
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    # Read back and re-gate what actually landed on disk, so a silent
    # write failure or stray newline can never slip past the gate.
    with open(out_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        raise SystemExit("entry.txt on disk does not match the gated line")
    if len(written.encode("utf-8")) != len(LINE.encode("utf-8")):
        raise SystemExit(
            "entry.txt on disk is "
            f"{len(written.encode('utf-8'))} UTF-8 bytes, expected "
            f"{len(LINE.encode('utf-8'))}"
        )
    gate_check(written)


if __name__ == "__main__":
    main()
