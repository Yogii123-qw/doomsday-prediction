"""Entry for The End Is Nigh: Funniest Doomsday Prediction.

Writes one fixed prediction line to /output/entry.txt when that
directory exists, and to entry.txt in the current directory otherwise.
"""

import os

# The entry text: 94 characters, one line, inside the 1 to 200 gate.
LINE = (
    "January 1, 2029: Terms update. Clause 47 deletes Earth. "
    "8 billion users already clicked Agree."
)


def main() -> None:
    path = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
