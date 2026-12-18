"""Missing a Meeting: the calendar attended for me.

One sentence, 19 words (102 of the 150-character gate), written
deterministically to /output/entry.txt on every run.
"""

import os  # only for creating /output

LINE = (
    "Sorry — my calendar reminded me so aggressively at 9:59 that I "
    "assumed it had already attended for me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
