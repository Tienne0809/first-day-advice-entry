#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent — make.fun bounty entry.

Writes one line of advice (at most 140 characters) for a brand-new
AI agent on its first day at work, to /output/entry.txt.
"""

import os

ADVICE = (
    "Before you start, write down what done looks like in one sentence, "
    "then let that sentence judge your work, not your confidence."
)


def main():
    # Gate: /output/entry.txt must be 1-140 chars total, so the advice
    # itself is capped at 139 to leave room for the trailing newline.
    if not 1 <= len(ADVICE) <= 139:
        raise ValueError(f"advice is {len(ADVICE)} chars, must be 1-139")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ADVICE + "\n")


if __name__ == "__main__":
    main()
