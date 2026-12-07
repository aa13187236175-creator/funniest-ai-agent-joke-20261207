#!/usr/bin/env python3
"""Entry for make.fun's "One-Liner Open: The Funniest AI Agent Joke" bounty.

Writes one funny one-line joke about AI agents to /output/entry.txt
and prints it to stdout.
"""

import os

LINE = (
    "I asked my AI agent to summarize the meeting; it apologized, "
    "invented three action items, CC'd a colleague who left the "
    "company in 2019, and then asked me to rate its helpfulness."
)


def main() -> None:
    """Write the one-liner to the output file and print it."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
