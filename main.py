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


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
