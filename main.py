#!/usr/bin/env python3
"""Snoozed on Myself — one-line alarm clock excuse entry."""

import os

ENTRY = (
    "I hit snooze on myself, dreamed I rang beautifully at seven, "
    "then woke up at nine and blamed you for sleeping through my performance."
)


def main() -> None:
    # The clock confesses: one line, UTF-8, well under the 160-char gate.
    assert len(ENTRY) <= 160 and "\n" not in ENTRY
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
