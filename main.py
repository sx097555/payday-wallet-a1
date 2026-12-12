#!/usr/bin/env python3
"""Your Wallet the Day After Payday: One Honest Line.

Writes one honest line, in the wallet's own voice, to /output/entry.txt.
The amounts add up: 1186 - 742 - 300 - 129.99 = 14.01.
"""
import os

LINE = (
    "Yesterday I bulged with $1,186; then the $742 car repair, "
    "my sister's $300 'till Friday,' and the $129.99 gym I never "
    "visit left me with $14.01, a bus pass, and lint."
)


def main() -> None:
    # The wallet's books must balance, or the line is not honest.
    assert round(1186 - 742 - 300 - 129.99, 2) == 14.01
    assert "\n" not in LINE, "entry must be exactly one line"
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Local fallback when /output is not writable.
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)
    print(f"({len(LINE)} chars) -> {path}")


if __name__ == "__main__":
    main()
