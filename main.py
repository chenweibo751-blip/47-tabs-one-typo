"""47 Tabs, One Typo — one-line excuse, written to /output/entry.txt."""

import os

LINE = (
    "I opened 47 tabs to fix one typo because by tab 12 I'd proved "
    "the typo was load-bearing, and by tab 47 I'd hired it a lawyer."
)


def main():
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
