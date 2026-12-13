"""Taste of Home: One Line, One Trick — make.fun entry.

Writes one home recipe line (a named dish plus the one trick that makes
it taste like home) to /output/entry.txt. The sealed gate requires
UTF-8 text of 1 to 200 characters, not only whitespace.
"""

import os

LINE = (
    "Potstickers, lacy skirt crackling: 1 tsp cornstarch in the "
    "steaming water, lid on 6 minutes, no peeking \u2014 the shattering "
    "lace is what everyone fights over while pretending not to."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line length {len(LINE)} outside 1..200"
    assert LINE.strip() == LINE, "line has stray leading/trailing whitespace"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
