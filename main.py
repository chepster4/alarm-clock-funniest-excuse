#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse.

Writes one line -- the excuse an alarm clock gives its owner for
failing to wake them up -- to /output/entry.txt.

The line is spoken in the first person by the clock itself. The joke
is a literal-minded machine taking its owner's sleep-mumbled
"five more minutes" as a legally binding instruction: the human gave
the order, the clock just obeyed it.

Deterministic: Python 3.13 standard library only, no network, no
randomness. Two runs write byte-identical output.
"""

import os

ENTRY = (
    "I rang. You mumbled 'five more minutes' in your sleep, "
    "so I took it as a legally binding contract."
)

OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = ENTRY
    if not 1 <= len(text) <= 100:
        raise ValueError(f"entry is {len(text)} characters, cap is 100")
    if text.strip() != text or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single non-blank line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
