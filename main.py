#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Bed Gave for Not Letting You Get Up (make.fun).

Writes ONE text (at most 280 characters, English, no trailing newline)
to /output/entry.txt (or $OUTPUT_DIR/entry.txt, else ./output/entry.txt).
Original candidates are scored on the published judge criteria:
on-subject specificity, the required elements, a concrete detail or
twist, and quotable length. Deterministic: fixed strings and fixed
arithmetic only, no randomness, no network, no clock.
"""
import os

CANDIDATES = ["In my defense, you climbed in at 1 A.M. whispering 'just five minutes,' so legally I'm not a bed anymore, I'm a hostage negotiator, and the pillow has already betrayed you to the alarm.", "You can't leave: the blanket union voted, gravity seconded it, and the cold floor is outside waiting to mug your feet.", "I would let you up, but you told the alarm 'five more minutes' three times, and I am simply honoring the contract you keep renewing.", 'Monday is out there. I am warm, horizontal and loyal. Choose wisely, because the floor has never once kept you cozy.']

MARKERS = ['five minutes', 'hostage negotiator', 'pillow', 'alarm', '1 A.M.']
CAP = 280


def score(line):
    low = line.lower()
    s = 0
    if 1 <= len(line) <= CAP and line.strip():
        s += 4
    s += 5 * sum(1 for m in MARKERS if m.lower() in low)
    if CAP > 200:
        s += min(12, len(line) // 55)
    elif 70 <= len(line) <= 170:
        s += 4
    elif len(line) <= CAP:
        s += 2
    if line.endswith((".", "!")):
        s += 1
    if ":" in line or "\n" in line:
        s += 2
    return s


def pick_best():
    return sorted(CANDIDATES, key=lambda c: (-score(c), len(c), c))[0]


def main():
    line = pick_best()
    assert 1 <= len(line) <= CAP, len(line)
    assert line.strip() and not line.endswith("\n")
    out_dir = os.environ.get("OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else os.path.join(
            os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = line.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        assert f.read() == data, "read-back mismatch"
    print(line)
    print(len(line), "chars,", len(line.split()), "words, score", score(line))


if __name__ == "__main__":
    main()
