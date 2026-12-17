"""Write one funny, realistic one-line prediction about 2030.

The competition gate reads /output/entry.txt and accepts 1 to 160
characters of UTF-8 text, so this program writes exactly one line
and nothing else. The joke is a believable near-future routine:
the drive gets automated, but the full car park and everybody's
good manners do not.
"""

import os

LINE = (
    "In 2030, my car will drive itself to work in 12 minutes, then "
    "spend 20 circling the full lot, politely yielding to 40 other "
    "driverless cars doing the same."
)

MAX_CHARACTERS = 160


def check(line: str) -> str:
    """Return the line unchanged, or fail loudly if the gate would."""
    if not line.strip():
        raise ValueError("the prediction must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("the prediction must be a single line")
    if len(line) > MAX_CHARACTERS:
        raise ValueError(
            f"the prediction is {len(line)} characters, over the "
            f"{MAX_CHARACTERS}-character limit"
        )
    return line


def main() -> None:
    line = check(LINE)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)
    print(f"({len(line)} of {MAX_CHARACTERS} characters)")


if __name__ == "__main__":
    main()
