"""Funniest One-Line Programmer Horoscope — v1.

Writes the winning horoscope line to /output/entry.txt.
The line is the whole work: one forecast, second person, with a sharp
turn at the end — git blame naming you for code older than your job.

Why this line: it keeps the horoscope voice ("The stars say ... this week"),
stays second person, and lands its joke on a sting every developer
recognises — being blamed for legacy code in a language they never learned.
No stock material: no Mercury retrograde, no Friday deploy, no 3 a.m. page.
"""

import os

LINE = "The stars say git blame will name you this week for a line you wrote before you were hired, in a language you have never learned."


def main() -> None:
    assert 1 <= len(LINE) <= 159, f"line must be 1-159 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"entry: {len(LINE)} chars")


if __name__ == "__main__":
    main()
