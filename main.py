"""The 2 AM fridge excuse: under 15 words, 100 characters max.

Writes a smart fridge's one-line excuse for the missing snacks
to /output/entry.txt. Deterministic, standard library only.
"""

import os

# Smart-fridge log voice: timestamped evidence, deadpan last words.
TEXT = "Log says: you ate the cheese here, door open, at 1:58. I just watched."


def main() -> None:
    assert len(TEXT.split()) < 15
    assert 1 <= len(TEXT) <= 100 and TEXT.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
