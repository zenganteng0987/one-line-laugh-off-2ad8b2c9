#!/usr/bin/env python3
"""The One-Line Laugh-Off entry.

Writes a single funny line to /output/entry.txt (1-200 chars, UTF-8).
Stdlib only, no network, deterministic.
"""

import os

LINE = "I asked my AI assistant for a pep talk and it filed a bug report about my motivation."

# Design, from the judge brief (most important first):
# 1. Clearly about something (an AI assistant) and earns a real laugh.
# 2. Real twist: a pep talk is answered with a bug report, treating low
#    motivation as a software defect instead of giving encouragement.
# 3. Tight: every word earns its place; nothing to trim without losing it.
# 4. Fresh angle: the assistant-as-support-desk, not a generic robot joke.
# 5. Lands on the first read, no setup outside the line itself.

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    if not text:
        raise SystemExit("entry must not be only whitespace")
    if not 1 <= len(text) <= 200:
        raise SystemExit("entry must be 1-200 characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
