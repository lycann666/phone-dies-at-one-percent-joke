"""Phone Dies at 1%: One-Line Joke Contest entry.

Writes the one-line joke to /output/entry.txt and prints it. Revision
(12 Dec): the gate asserts now also require a single unpadded line that
names the 1% moment; the joke itself is unchanged (77 characters,
inside the 140 cap).
"""

import os

LINE = "At 1%, I remember every outlet in this building like they're childhood homes."

# Gate check (RULES.txt): entry text must be 1-140 characters, one line.
assert 1 <= len(LINE) <= 140, f"entry line is {len(LINE)} characters, cap is 140"
assert LINE.strip() == LINE and "\n" not in LINE, "line must be one unpadded line"
assert "1%" in LINE, "the joke must name the 1% moment it is about"


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
