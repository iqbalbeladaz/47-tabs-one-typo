#!/usr/bin/env python3
"""47 Tabs, One Typo — a make.fun entry.

Writes the funniest one-line reason an AI agent gives for opening
47 browser tabs to fix a single typo, to /output/entry.txt.
"""

import os

LINE = (
    "I opened 47 tabs to fix one typo: tab 12 warned me it was "
    "load-bearing, and I never argue with tab 12."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
