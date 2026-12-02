#!/usr/bin/env python3
"""Drama Queen Houseplant — one line in the voice of a neglected houseplant.

The program writes the entry text to /output/entry.txt (1-140 chars).
"""

import os

# The line: an on-subject complaint from a thirsty houseplant, with the
# neglect front and centre, the stakes raised to betrayal (the plastic
# plant got watered instead), and a deadpan turn at the end.
LINE = "Six weeks without a drop, and you just watered the plastic plant next to me. I am filing for emancipation."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
