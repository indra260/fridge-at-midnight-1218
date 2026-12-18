"""One Line: The Fridge at Midnight.

Writes the single entry line to /output/entry.txt, per the kit gate:
UTF-8 text of 1 to 280 characters, one sentence.

The joke is a reversal: I open the fridge to judge whether the
leftovers are still good, and the leftovers return the exact same
judgment on me. "Still good" does double duty -- not spoiled, and
doing all right -- and the twist lands in the final three words,
with nothing after the punchline. It deliberately avoids the stock
fridge moves (the sad light, the snack raid, the diet vow).
"""

import os

LINE = (
    "At midnight I open the fridge to check whether the leftovers are "
    "still good, and the leftovers \u2014 fair question \u2014 are "
    "checking whether I am."
)


def check(line: str) -> None:
    """Fail loudly rather than ship an entry the gate would refuse."""
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be a single sentence")


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
