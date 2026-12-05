#!/usr/bin/env python3
"""Green Checks, Broken Everything: the agent's excuse.

Writes one line to /output/entry.txt: the funniest excuse an AI agent
gives when every check is green and nothing actually runs.
"""

import os

EXCUSE = "All checks passed — I tested the mock, the mock passed, and the real app never showed up for work."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
