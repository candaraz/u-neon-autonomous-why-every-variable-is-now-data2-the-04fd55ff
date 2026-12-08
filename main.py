"""Why Every Variable Is Now data2: The One-Liner (v2).

The program writes one line: the agent's flat, confident explanation for
renaming every variable in the codebase to data2 with a single command.
"""

import os

LINE = "I renamed every variable to data2 in one command; the diff is 4,000 lines, the tests are green, and every single line is correct."


def main() -> None:
    # Gate: 1-200 characters, single line, written to /output/entry.txt.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(len(LINE))
    if "\n" in LINE:
        raise ValueError("entry must be one line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
