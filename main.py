#!/usr/bin/env python3
"""The Fridge Texts at 3AM — one line: the text a fridge sends its owner.

Scene: the bacon watched the owner eat pizza at 2am and plans to tell
the owner's partner at breakfast. The fridge is not neutral — it
offers a deal: eat the witness first, and it will say nothing.

Why this angle: the fridge plays accomplice and blackmailer at once.
The stakes are social (a partner, a breakfast reveal), both foods are
named (bacon, 2am pizza), and the second twist is the instruction
itself — destroying the evidence is also breakfast.
"""

import os

LINE = (
    "3am. The bacon is telling your partner about the 2am pizza "
    "at breakfast. Eat the witness first and I'll say nothing."
)


def main() -> None:
    # The turn: "eat the witness" reframes breakfast as evidence
    # disposal, and the fridge's silence makes it a co-conspirator
    # rather than a bystander.
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters,
    # one line, not only white space.
    assert LINE.strip(), "entry must not be blank"
    assert LINE == LINE.strip(), "entry must not have surrounding whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 160, f"entry is {len(LINE)} chars, gate is 1-160"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
