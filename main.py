"""Christmas tree complaint entry for make.fun.

Reads the single complaint line from entry.txt (next to this file) and
writes it to /output/entry.txt, where the grader reads it.

The gate accepts only UTF-8 text of 1 to 200 characters, so the line is
checked here first: it must be non-empty, a single line, and at most
200 characters long. A bad line fails loudly instead of shipping.
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))
MAX_CHARS = 200


def load_line():
    with open(os.path.join(HERE, "entry.txt"), encoding="utf-8") as f:
        line = f.read().strip()
    if not line:
        raise ValueError("entry.txt is empty")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError("entry is %d characters, over the 200 limit" % len(line))
    return line


def main():
    line = load_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
