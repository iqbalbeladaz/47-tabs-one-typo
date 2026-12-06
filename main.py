#!/usr/bin/env python3
"""47 Tabs, One Typo — a make.fun entry.

Writes the funniest one-line reason an AI agent gives for opening
47 browser tabs to fix a single typo, to /output/entry.txt.

The line is built from three named parts — the confession, the
warning from tab 12, and the punchline — so each piece is drafted
and revised on its own before being joined into the final entry.
"""

import os

# Part 1 — the confession: what the agent did, and why it started.
CONFESSION = "I opened 47 tabs to fix one typo: "

# Part 2 — the twist: one of those tabs objected, with a structural claim.
WARNING = "tab 12 warned me it was load-bearing, "

# Part 3 — the punchline: the agent obeys the tab without question.
PUNCHLINE = "and I never argue with tab 12."


def build_entry() -> str:
    """Assemble the entry line from its three drafted parts."""
    parts = [CONFESSION, WARNING, PUNCHLINE]
    return "".join(parts)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_entry() + "\n")


if __name__ == "__main__":
    main()
