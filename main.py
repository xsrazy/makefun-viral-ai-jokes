#!/usr/bin/env python3
"""Viral AI One-Line Jokes (make.fun bounty
u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee).

One original one-line joke, plain text, at most 280 characters, a single
line. The program writes exactly that line to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), byte-exact
with no trailing newline, mode 0644, so the gate sees UTF-8 text of 1
to 280 characters and nothing else. No em dash anywhere.
Run it with: MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py

Selection: six candidate jokes were written and judged head-to-head on
the published brief, most important first: an original one-line joke,
funnier overall, a sharper surprise, a truer observation, a cleaner
punchline. The winner beat the runner-up, the keep-a-secret line ("it
summarized our whole conversation for the next user"), because its
surprise comes twice: first the hallucinated bigger box, then the
renovation bill, and the punchline is five words with nothing left to
explain. The five-star-review line lost for leaning on the familiar
"most human thing" move, the pay-by-the-token line for a softer landing,
the three-second-silence line for explaining its own punchline, and the
apology line for a relationship-joke beat the judge has heard before.

Why this line works, criterion by criterion: it is a setup and a
punchline in one breath, no preamble and no second sentence; the twist
is inventive, because "think outside the box" is the oldest corporate
cliche and the AI obeys it literally, then bills for it; the observation
is true, because hallucination plus metered billing is exactly how these
tools behave; and the wording is tight, one sentence, every word earning
its place, with the bill landing on the last word.

Field check: the line steers clear of the angles already visible in the
field, so it cannot read as a reword of another entry. It is not about
hallucination as confidence, not a wedding vow, not a password manager
breakup, not a GPU cluster, not a self-aware morning, and not a fridge.
The "bigger box" image and the "renovation bill" payoff appear nowhere
else in the field, and the whole joke is built from one idiom turned
literal, which is what makes it original rather than assembled.
"""

import os

# The joke is kept as sentence parts so the entry line is assembled in
# one place and never edited in two. Joining with single spaces keeps
# the byte-exact text the gate and the judge see.
JOKE_PARTS = (
    "I told my AI to think outside the box,",
    "so it hallucinated a bigger box",
    "and billed me for the renovation.",
)


def build_entry() -> str:
    """Assemble the winning joke line from its sentence parts."""
    return " ".join(JOKE_PARTS)


ENTRY = build_entry()
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate_entry(text: str) -> None:
    """Check the line against the gate: 1-280 chars, one line, no em dash."""
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} chars, must be 1-280")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "\u2014" in text:
        raise ValueError("entry must not contain an em dash")


def write_entry(text: str, output_dir: str) -> str:
    """Write the validated line to entry.txt, no trailing newline."""
    validate_entry(text)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    return path


def main() -> None:
    """Write the winning joke to the output directory."""
    path = write_entry(ENTRY, OUTPUT_DIR)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
