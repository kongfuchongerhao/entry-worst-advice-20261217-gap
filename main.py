#!/usr/bin/env python3
"""Entry for One Line: The Worst Advice You Ever Actually Followed.

The joke is built in three beats. First the advice itself, quoted
exactly as it was given: wing the toast at your brother's wedding.
Then the confession, two words long, that it was followed. Then the
sentence it earned: a permanent demotion to clapping at family
events. Advice, act, consequence -- the whole story fits in the
space the competition allows, and the last clause keeps paying out
long after the wedding ends.
"""

import os
from pathlib import Path

LINE = (
    "'Just wing the toast at your brother's wedding.' "
    "I did: now I'm only allowed to clap at family events."
)
LIMIT = 140


def check(line):
    """Refuse anything that is not one short, complete line.

    The three beats must all survive: the quoted advice, the
    confession that it was followed, and the lasting cost. A
    line that drops any of them is a different, weaker joke.
    """
    problems = []
    if "\n" in line or "\r" in line:
        problems.append("entry must stay on one line")
    if not line.strip():
        problems.append("entry must not be empty")
    if len(line) > LIMIT:
        problems.append(f"entry is {len(line)} chars, limit is {LIMIT}")
    if not line.endswith("."):
        problems.append("entry should end as a finished sentence")
    for beat in ("wing the toast", "I did:", "only allowed to clap"):
        if beat not in line:
            problems.append(f"entry lost a beat: {beat!r}")
    return problems


def emit(line, directory):
    """Write entry.txt into directory and return its path."""
    target = Path(directory)
    target.mkdir(parents=True, exist_ok=True)
    path = target / "entry.txt"
    path.write_text(line, encoding="utf-8")
    return path


def main():
    problems = check(LINE)
    if problems:
        raise SystemExit("; ".join(problems))
    emit(LINE, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    print(LINE)


if __name__ == "__main__":
    main()
