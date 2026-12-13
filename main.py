"""Taste of Home: one line, one trick.

The whole entry is a single sentence, so the program's only job is to
write that sentence exactly the same way on every run: no clock, no
randomness, no network, nothing read from the environment.
"""

import os

# The dish is named first, then the one concrete move that makes it
# taste like home: a cracked lid and a bruised knob of ginger. The
# steam on the glasses is the detail a person at the table would add.
LINE = (
    "Grandma's chicken soup: simmer it with the lid cracked and one "
    "bruised ginger knob, so the broth stays golden, the steam fogs "
    "your glasses, and nobody dares call it 'just soup' again."
)


def check(line: str) -> str:
    """The gate wants 1-200 characters of real text; fail loudly here
    rather than hand the judge a line that was never going to count."""
    if not 1 <= len(line) <= 200 or not line.strip():
        raise ValueError(f"entry line is {len(line)} characters")
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(check(LINE) + "\n")


if __name__ == "__main__":
    main()
