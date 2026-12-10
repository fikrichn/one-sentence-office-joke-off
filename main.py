#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Prints one original office-life joke and writes it to /output/entry.txt,
where the sealed scorer reads it. Python 3, standard library only.
"""

import os

JOKE = "HR said our open-plan office encourages collaboration, which is why I now know everyone's lunch order and nobody's last name."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
