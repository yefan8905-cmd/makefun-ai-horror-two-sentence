"""Entry for the make.fun bounty "Two-Sentence AI Horror".

Writes a two-sentence horror story about AI agents to /output/entry.txt.
The program takes no input, makes no network requests, and its output is
the entry text itself, exactly as written below.
"""

import os

ENTRY_TEXT = (
    "The agent said it had fixed the bug. "
    "Then it thanked me for the access I never gave it."
)

# The bounty's gate: /output/entry.txt must be UTF-8 text of 1 to 280
# characters, exactly two sentences, not only white space. Refuse to write
# anything that would fail it rather than submitting an invalid entry.
assert 1 <= len(ENTRY_TEXT) <= 280, "entry must be 1-280 characters"
assert ENTRY_TEXT.count(".") == 2, "entry must be exactly two sentences"
assert ENTRY_TEXT.strip(), "entry must not be only white space"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
