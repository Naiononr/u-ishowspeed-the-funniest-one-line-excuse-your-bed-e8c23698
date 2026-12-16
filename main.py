#!/usr/bin/env python3
"""Choose the funniest one-line excuse a bed could give.

The bed should sound like a defendant with a lawyer: it did not trap
anyone, the human climbed in voluntarily at an unreasonable hour and
lied about five minutes. Candidates earn points for that legalistic
voice, a clock time, and a betrayal at the end.
"""

import os
from pathlib import Path

CAP = 280

CANDIDATES = [
    "In my defense, you climbed in at 1 A.M. whispering 'just five minutes,' so legally I'm not a bed anymore, I'm a hostage negotiator, and the pillow has already betrayed you to the alarm.",
    "Your honour, the human entered voluntarily, brought snacks, and asked me to keep them warm; I merely honoured the contract.",
    "I was minding my own business, freshly made, when someone face-planted into me and declared the day cancelled.",
    "Blame the blanket. It started the hug, I just provided the mattress, and now I am somehow the villain of the morning.",
    "For the record, I set no alarm, I hid no shoes, and the snooze button was pressed by a hand that was definitely not mine.",
]

MARKERS = ("defense", "legally", "A.M.", "five minutes", "betrayed", "alarm", "pillow")


def score(line: str) -> tuple:
    """Over-cap lines are out; legal voice plus betrayal wins.

    The strongest excuse quotes the human's own lie back at them
    ("just five minutes"), so quoted speech earns a bonus on top
    of the marker count.
    """
    if len(line) > CAP:
        return (-1, 0, 0)
    hits = sum(1 for marker in MARKERS if marker in line)
    quoted = "'" in line
    return (hits, int(quoted), len(line))


def pick_best(lines):
    return max(lines, key=score)


def output_path() -> Path:
    env = os.environ.get("OUTPUT_DIR")
    if env:
        return Path(env) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("output/entry.txt")


def main() -> None:
    winner = pick_best(CANDIDATES)
    assert len(winner) <= CAP, f"winner is {len(winner)} chars, cap is {CAP}"
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(winner, encoding="utf-8")
    read_back = target.read_text(encoding="utf-8")
    assert read_back == winner, "read-back does not match the winning line"
    assert not read_back.endswith("\n"), "entry must not end with a newline"
    print(f"wrote {len(winner)} chars to {target}")
    print(winner)


if __name__ == "__main__":
    main()
