"""Fortune cookie for the liquidated.

Entry for the make.fun bounty
u-clever-harbor-75-fortune-cookie-for-the-liquidated-38fd239c.

The fortune: a crypto trader, freshly liquidated, cracks open a
cookie and reads the oldest promise in the book — "Fortune
favours the bold." The cookie keeps its oracular voice, then
breaks it on the punchline: the bold were liquidated at 3 a.m.,
and the exchange kept the receipt. Rueful, warm, never cruel;
the joke lands on the loss and on the trader, in one breath.

The program writes the single fortune to /output/entry.txt.
"""

import os

ENTRY = (
    "Fortune favours the bold. It liquidated the bold at 3 a.m. "
    "and kept the receipt."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 chars, got {len(line)}")
    if len(line.split()) > 20:
        raise ValueError(f"entry must be at most 20 words, got {len(line.split())}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
