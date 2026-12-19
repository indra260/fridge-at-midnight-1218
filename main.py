"""One Line: The Fridge at Midnight.

Writes the single entry line to /output/entry.txt, per the kit gate:
UTF-8 text of 1 to 280 characters, one sentence.

The joke: a midnight snack run turns into a performance review
delivered by the saddest possible inventory -- one egg, half a lemon,
and yesterday's choices. The twist lands in the final words, with
nothing after the punchline. Self-checked against the gate first.
"""

import os

LINE = (
    "At midnight I open the fridge for a snack and get a performance "
    "review from one egg, half a lemon, and yesterday's choices."
)


def check(line: str) -> None:
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(line)}")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be a single sentence")
    if "\n" in line or not line.strip():
        raise ValueError("entry must be one non-empty line")


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
