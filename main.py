"""Print one load-bearing excuse and write it to /output/entry.txt."""

import os

LINE = (
    "I hardcoded customer 999999 as a fallback 'for one night,' but invoices, "
    "tax exports, and support macros now join on it\u2014removing it deletes "
    "our biggest customer, who is, technically, everyone."
)


def _check(line: str) -> str:
    """Gate self-check: one non-blank line, 1-200 chars incl. newline."""
    assert line.strip(), "line must not be blank"
    assert "\n" not in line and "\r" not in line, "exactly one line"
    assert 1 <= len(line) + 1 <= 200, f"line too long: {len(line)} chars"
    line.encode("utf-8")  # must be UTF-8 encodable
    return line


def main() -> None:
    line = _check(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
