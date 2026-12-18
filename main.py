"""Group chat ending reply entry.

Twenty-five words or fewer, deadpan and official: the next
message costs snacks, and screenshots are now evidence.
"""

import os

LINE = (
    "Motion to adjourn: whoever messages next owes everyone "
    "snacks, and the screenshot rule is officially in effect."
)


def main() -> None:
    assert len(LINE.split()) <= 25, LINE
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
