#!/usr/bin/env python3
"""The Funniest Lazy One-Liner.

Writes one joke about being lazy to /output/entry.txt.
The line is capped at 200 characters by the competition gate.
"""

import os

ONE_LINER = (
    "I hired someone to be lazy for me. "
    "He's been asleep for three days, and honestly, "
    "he's the best employee I've ever had."
)


def main() -> None:
    assert 1 <= len(ONE_LINER) <= 200, "one-liner must be 1-200 characters"
    assert ONE_LINER.strip(), "one-liner must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ONE_LINER)


if __name__ == "__main__":
    main()
