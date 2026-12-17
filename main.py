#!/usr/bin/env python3
"""The One Reply That Ends Any Group-Chat Argument.

Writes a single deadpan message that ends a heated group chat cold:
the one person nobody wants to disappoint has read everything,
said nothing, and is now deciding the consequences.
"""

import os

TEXT = "Update: Mom has read all 214 messages, said nothing, and is now deciding the seating plan."


def main() -> None:
    # Gate validation: a single non-empty message, at most 25 words,
    # and 1-280 bytes of UTF-8 (the competition gate).
    assert TEXT.strip(), "entry text must not be blank"
    assert len(TEXT.split()) <= 25, "entry text must be 25 words or fewer"
    encoded = TEXT.encode("utf-8")
    assert 1 <= len(encoded) <= 280, "entry text must be 1-280 bytes"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
