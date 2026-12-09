#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes a single debugging rule (one sentence, under 200 characters) to
/output/entry.txt. Stdlib only, fully deterministic: the same rule, byte
for byte, on every run.

The rule targets the silent-success trap: a call that reports success while
nothing actually changed. The move is to verify the effect itself instead of
trusting the return code.
"""

import os

RULE = (
    "If it says success but nothing changed, don't trust the return code "
    "\u2014 verify the effect: check the row, the file, the balance, "
    "because silent failures are the bugs that ship."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = RULE.strip()
    assert 1 <= len(text) <= 200, "rule must be 1-200 characters"
    assert "\n" not in text, "rule must be a single line"
    assert text.count(".") == 1 and text.endswith("."), "rule must be one sentence"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the gate counts characters, and fewer bytes win
    # an exact tie on win rate.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
