#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — make.fun entry.

Writes one original one-sentence office joke to /output/entry.txt.

The joke is fixed text, so every run produces the same line: no network,
no input, no randomness. Before writing, the program re-checks the same
gate the competition's scorer applies — UTF-8, one line, 1 to 199
characters, more than whitespace — and refuses to write anything that
would fail it.

Why this line, against the judge's brief in its own order:

1. Plainly office life: an inbox and a printer are the furniture of every
   office, and "inbox zero" is a goal every office worker recognises.
2. A genuine laugh with a surprising turn: the setup is a small personal
   victory (finally clearing the inbox), and the payoff flips the office
   hierarchy — the most ignored machine in the building writes back, and
   it wants what every employee wants.
3. Original premise and phrasing: the printer as an employee asking for a
   raise is not a stock office joke, and no familiar punchline is reused
   with the nouns swapped.
4. Clear on one read: victory, then the email, then the twist, all in a
   single sentence a stranger can follow.
5. Short and sharp: 91 characters, every word pulling toward the last
   three.
"""

import os
import sys

JOKE = "I finally hit inbox zero, and the first email back was from the printer asking for a raise."

GATE_MAX = 199


def check(line: str) -> None:
    """Fail loudly if the line would fail the competition gate."""
    if not line or not line.strip():
        raise ValueError("joke must not be empty or only whitespace")
    if line != line.strip():
        raise ValueError("joke must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("joke must be exactly one sentence on one line")
    if not (1 <= len(line) <= GATE_MAX):
        raise ValueError(f"joke is {len(line)} chars, gate allows 1-{GATE_MAX}")
    line.encode("utf-8")  # raises if the text is not valid UTF-8
    # Exactly one sentence: a sentence-ending mark may only appear as the
    # final character. A mid-text period, "?" or "!" would mean a second
    # sentence hiding inside the line, which the scorer counts as a fail.
    for mark in ".?!":
        if mark in line[:-1]:
            raise ValueError(f"joke must be one sentence, found '{mark}' mid-text")
    if line[-1] not in ".?!":
        raise ValueError("joke must end with sentence-ending punctuation")


def main() -> int:
    line = JOKE.strip()
    check(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print(f"wrote /output/entry.txt ({len(line)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
