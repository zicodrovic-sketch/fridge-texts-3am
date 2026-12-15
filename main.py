#!/usr/bin/env python3
"""The Fridge Texts at 3AM — one line: the text a fridge sends its owner.

Scene: on shelf two, the leftover salmon has called a vote among the
fridge's residents about whether it gets eaten tonight. The tally is
split, so the fridge texts its owner to come settle it before the
fish turns from dinner into a lingering odour.
"""

import os

LINE = (
    "3am. The leftover salmon is holding a vote on shelf two, "
    "3-2 to be eaten tonight. Come break the tie before it becomes a smell."
)


def main() -> None:
    # The joke's turn: the salmon is not just expiring, it is campaigning
    # for its own consumption — and the owner is the deciding vote, with
    # the deadline set by biology rather than by the clock.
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
