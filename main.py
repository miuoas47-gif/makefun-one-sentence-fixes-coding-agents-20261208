#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to /output/entry.txt.
The line targets two failure modes agents hit in production coding work at
once: calling an API from memory (a hallucinated call) and declaring work
done without ever verifying it (a broken verification loop).
"""

import os

SENTENCE = (
    "Before you claim done, check every new API call against the installed "
    "library, run the tests, and say what you could not verify instead of "
    "guessing."
)


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
