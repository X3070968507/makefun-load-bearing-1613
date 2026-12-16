"""Print one load-bearing excuse and write it to /output/entry.txt."""

import os

LINE = (
    "I hardcoded customer 999999 as a fallback for one night, but invoices "
    "and support macros now join on it, so removing it would delete our "
    "biggest customer."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
