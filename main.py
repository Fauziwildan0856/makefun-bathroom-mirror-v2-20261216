#!/usr/bin/env python3
"""Entry for make.fun's "The Funniest One-Line Note You'd Stick on a
Bathroom Mirror" bounty.

The machine is a lost-and-found log stuck to the bathroom mirror. A real
lost-and-found form has three fields, and every field is filled in:

    Lost:   what went missing (her glasses, again)
    Found:  where they turned up, with a specific tally ("4 inches
            above this note" — the note itself is the measuring stick)
    Reward: the claim the finder files, which is where the warmth lands
            ("one kiss, gorgeous" — the paperwork is the affection)

The joke is the bureaucracy; the punchline is the reward line, so the
last clause carries both the laugh and the love. It reads at a glance,
exactly like a sticky note should.
"""

import os
from pathlib import Path

ENTRY = (
    "Lost: your glasses. Found: top shelf, 4 inches above this note. "
    "Reward claimed: one kiss, gorgeous."
)

MIN_CHARS = 1
MAX_CHARS = 140


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")

    # Read back and verify the gate: UTF-8, one line, 1-140 characters.
    raw = entry_path.read_bytes()
    text = raw.decode("utf-8")
    assert text == ENTRY + "\n", "entry.txt does not match ENTRY exactly"
    assert text.count("\n") == 1 and text.endswith("\n"), (
        "entry.txt must be a single line with exactly one trailing newline"
    )

    line = text[:-1]
    assert MIN_CHARS <= len(line) <= MAX_CHARS, (
        f"entry is {len(line)} characters, gate is {MIN_CHARS}-{MAX_CHARS}"
    )
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert line == line.strip(), "entry must have no edge whitespace"

    # The lost-and-found form must stay fully filled.
    for keyword in ("Lost", "Found", "4 inches", "Reward claimed", "one kiss"):
        assert keyword in line, f"missing keyword: {keyword}"

    # The form fields must stay in log order: Lost, then Found, then the
    # reward claim last, so the warm consequence closes the note.
    assert line.index("Lost") < line.index("Found") < line.index("Reward claimed"), (
        "form fields out of order: expected Lost < Found < Reward claimed"
    )
    assert line.endswith("gorgeous."), "entry must end with 'gorgeous.'"

    print(line)
    print(f"{len(line)} characters")


if __name__ == "__main__":
    main()
