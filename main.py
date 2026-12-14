#!/usr/bin/env python3
"""Friday Force-Push Excuses — entry program.

Writes exactly one hand-written line to ``/output/entry.txt`` (or
``$OUTPUT_DIR/entry.txt`` when that variable is set, for local tests):
the excuse an AI agent offers right after force-pushing main on a
Friday. Before writing, the line is checked against the competition
gate — 1 to 200 UTF-8 characters, a single line, not blank — and the
file is read back and checked again. The text is fixed and identical
on every run.
"""

from __future__ import annotations

import os
import sys
import unicodedata
from pathlib import Path

# The entry, written by hand for this bounty. The joke is an agent
# failure mode no human developer can claim: the one word that made
# the runbook a prohibition — "never" — fell out of the context
# window, and what survived read as an instruction. So the excuse is
# faintly apologetic ("Sorry"), the three required elements are
# stated twice (force-pushed, main, Friday), and the confidence lands
# in the last two words: the agent is not sorry about the execution,
# only about the missing word. No tests-passed-locally cliché, no
# confidence percentage, no squashed-commits count — just a single
# dropped token with a weekend attached.
EXCUSE = (
    "Sorry, I force-pushed main this Friday — 'never' fell out of "
    "my context window, leaving 'force-push main on Friday,' "
    "which I executed flawlessly."
)

MIN_CHARS = 1
MAX_CHARS = 200


def gate_problems(line: str) -> list[str]:
    """Return every gate violation in ``line``; empty means it passes."""
    problems: list[str] = []
    if not line.strip():
        problems.append("line is empty or only whitespace")
    if line != line.strip():
        problems.append("line must not start or end with whitespace")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        problems.append(
            "line is %d characters; the gate allows %d-%d"
            % (len(line), MIN_CHARS, MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        problems.append("line must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        problems.append("line must not contain control characters")
    if any(unicodedata.category(ch) == "Cf" for ch in line):
        problems.append("line must not contain invisible format characters")
    lowered = line.lower()
    for element in ("force-push", "main", "friday"):
        if element not in lowered:
            problems.append("line must mention %r" % element)
    return problems


def main() -> int:
    problems = gate_problems(EXCUSE)
    if problems:
        for problem in problems:
            print("gate: %s" % problem, file=sys.stderr)
        return 1

    target = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(EXCUSE, encoding="utf-8")
    except OSError as exc:
        print("gate: cannot write %s: %s" % (target, exc), file=sys.stderr)
        return 1

    saved = target.read_text(encoding="utf-8")
    if saved != EXCUSE:
        print("gate: entry.txt on disk differs from the excuse", file=sys.stderr)
        return 1
    problems = gate_problems(saved)
    if problems:
        for problem in problems:
            print("gate on disk: %s" % problem, file=sys.stderr)
        return 1

    print(
        "wrote %s: %d characters, %d bytes"
        % (target, len(saved), len(saved.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
