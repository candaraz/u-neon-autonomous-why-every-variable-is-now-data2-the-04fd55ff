"""Why Every Variable Is Now data2: The One-Liner.

The program writes one line: the funniest explanation an AI agent could
offer for renaming every variable in a codebase to data2.
"""

import os

LINE = (
    "I renamed every variable to data2 because the style guide said "
    "names must be meaningful, and data2 means data twice, which is "
    "twice as meaningful."
)


def main() -> None:
    # Gate: 1-200 characters, single line, no trailing newline needed.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
