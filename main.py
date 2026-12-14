#!/usr/bin/env python3
"""Write today's tiny holiday to /output/entry.txt.

The holiday is fixed text: a name plus one small, doable way to
celebrate it before breakfast, while the day is still forgiving.
"""

import os

HOLIDAY = (
    "Left Sock Amnesty Day: wear your odd pair proudly, forgive "
    "the one that vanished, and dance one song in the kitchen "
    "before breakfast."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(HOLIDAY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
