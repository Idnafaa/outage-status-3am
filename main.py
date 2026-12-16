#!/usr/bin/env python3
"""
3 A.M. outage status line.

Calm first: admit the outage, say work is happening, and tell people to
stop refreshing. The joke is saved for the end, where the servers are
treated as suspects who might confess, and a concrete update time keeps
the whole thing trustworthy.
"""

import os

# Three jobs in 140 characters: honesty, steadiness, one smile.
ADMISSION = "We're down and on it\u2014no need to refresh."
STEADYING = "Grab water, breathe;"
PROMISE = "next update in 15 minutes, sooner if the servers confess."


def status_line() -> str:
    return " ".join((ADMISSION, STEADYING, PROMISE))


def publish() -> None:
    line = status_line()
    if not line.strip() or len(line) > 140 or "\n" in line:
        raise ValueError(f"status line runs {len(line)} chars, cap is 140")
    directory = os.getenv("MAKEFUN_OUTPUT_DIR") or os.getenv("OUTPUT_DIR") or "/output"
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as out:
        out.write(line)
        out.write("\n")


if __name__ == "__main__":
    publish()
