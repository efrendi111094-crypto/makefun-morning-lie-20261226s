"""One sentence: the small lie told every morning (<=240 chars)."""

import os

TEXT = (
    "At 6:10 I tell myself I'll just check the weather, then eat a real "
    "breakfast at the table like a person, knowing I'll be scrolling in "
    "bed with cold coffee until 6:47 again."
)

OUT = "/output/entry.txt"


def main() -> None:
    # Gate guard: one sentence, single line, at most 240 characters.
    assert "\n" not in TEXT and 1 <= len(TEXT) <= 240, len(TEXT)
    assert TEXT.endswith(".") and TEXT.count(". ") == 0
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
