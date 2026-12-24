"""Late Again — one-line excuse entry.

Writes the entry line to /output/entry.txt, creating the
output directory first if it does not already exist.
"""

import os

# Final wording: the train, the bus, and the debt to Dale.
LINE = (
    "Sorry — my 8:10 train left at 8:09, my backup bus needed "
    "exact change, and I now owe a stranger named Dale $2."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
