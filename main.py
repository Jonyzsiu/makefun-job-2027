"""Write one sharp line about AI and my job in 2027 to /output/entry.txt.

Pure standard library, deterministic: no network, no clock, no randomness.
The entry is a single fixed sentence (128 characters).
"""

import os

ENTRY = (
    "By 2027 my AI replacement will do my job in four seconds, "
    "then spend the rest of the day explaining why none of it is its fault."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
