"""One Line: The Funniest Reason You Are Running Late Today entry.

Writes one original excuse for being late to /output/entry.txt.
The competition gate allows 1 to 200 characters.
"""

import os

# Named beats: the excuse, the overconfident GPS, the detour, and the payoff.
SETUP = "I'm late because my GPS said 'recalculating' with such confidence"
DETOUR = "I followed it into a drive-thru"
PAYOFF = "and emerged with breakfast for three."

LINE = f"{SETUP} {DETOUR} {PAYOFF}"

MAX_CHARS = 200


def build_line() -> str:
    """Return the excuse, checked against the gate."""
    line = LINE.strip()
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars, gate is 1-{MAX_CHARS}"
    assert "\n" not in line, "entry must be a single line"
    return line


def main() -> None:
    line = build_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)
    print(line)


if __name__ == "__main__":
    main()
