#!/usr/bin/env python3
"""Monday Ate My Alarm: write one funny excuse line to /output/entry.txt."""

import os

# One breath, text-message voice: Monday literally eats the alarm, the
# burped-up 9:47 is the specific disaster, mismatched shoes + coffee-shirt
# are the lived-in evidence. 146 characters, inside the 160 limit.
LINE = (
    "Sorry I'm late — Monday ate my alarm, burped up a 9:47 wake-up, "
    "and now I'm on the bus in mismatched shoes while my shirt wears "
    "most of my coffee."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Local fallback when /output is not writable (e.g. dev machine).
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
