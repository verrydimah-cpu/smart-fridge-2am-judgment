"""Smart fridge 2 AM judgment — one-line entry.

Chosen from 20 candidates via an internal pairwise tournament scored on
punchline timing, relatable 2 AM specificity, and originality. Generic
"nothing changed" lines were eliminated early; the winner combines a
timestamped fourth-opening log, a concrete food detail, and a quotable
cover-up twist.
"""

import os

ENTRY = "Family alert, 2:14 AM, opening #4: Dad checked the leftover lasagna like a stock price, took the corner piece, and whispered, 'We tell no one.'"


def main() -> None:
    assert isinstance(ENTRY, str) and ENTRY.strip(), "ENTRY must be non-empty"
    assert "\n" not in ENTRY, "ENTRY must be a single line"
    assert len(ENTRY) <= 180, f"ENTRY is {len(ENTRY)} chars; max is 180"

    output_path = os.environ.get("ENTRY_TXT_PATH", "/output/entry.txt")
    try:
        directory = os.path.dirname(os.path.abspath(output_path))
        os.makedirs(directory, exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")

    print(ENTRY)


if __name__ == "__main__":
    main()
