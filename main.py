"""An alarm clock explains itself: it rang at seven, got snoozed like
a debt collector, and chose dignified silence over another round.
"""

import os

LINE = (
    "I did ring at 7, but you hit snooze like it owed you money, "
    "so I took the hint and retired to the nightstand to watch you panic in silence."
)


def alarm_clock() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # the entry: one line, 139 characters, in the alarm clock's voice


if __name__ == "__main__":
    alarm_clock()
