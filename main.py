#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off — Sirius entry.

Writes one line, the funniest single excuse for arriving late, to
/output/entry.txt.

The joke, in one idea: the wall clock stopped — not broken, but loyal.
It froze at 7:58 out of solidarity with its owner, and the owner trusted
it completely until the meeting started without him. The turn is the
clock as an ally, not a broken appliance, and the punch lands on
"started without me": the clock kept its promise, the world did not wait.
"""

LINE = (
    "Sorry I'm late \u2014 my wall clock stopped at 7:58 out of solidarity, "
    "and I trusted it until the meeting started without me."
)


def main(argv):
    out = argv[1] if len(argv) > 1 else "/output/entry.txt"
    import os

    # Gate self-check: the sealed scorer wants 1-140 chars, one line.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    assert LINE == LINE.strip()  # no leading/trailing whitespace
    assert LINE.count(".") == 1  # one sentence
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    import sys

    raise SystemExit(main(sys.argv))
