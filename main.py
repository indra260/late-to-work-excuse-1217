"""Funniest excuse for being late to work: write one line to /output/entry.txt.

Pass 2 (final): duel winner. The parade line was more visual but longer;
the early bus is tighter, easier to say to a manager, and the 6:40/6:39
precision flips the usual assumption — the bus being early is the problem.
"""

import os

LINE = (
    "Sorry I'm late \u2014 my 6:40 bus arrived at 6:39, and I refuse to "
    "encourage that kind of optimism."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
