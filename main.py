"""late-excuse-120 - a make.fun entry.

Running this program writes the entry text to /output/entry.txt
(or to $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os

# Under 120 characters there is no room for a story, so the
# excuse has to be one image: the alarm did its job, the human
# negotiated, and the negotiation is the whole crime.
# Snooze-button diplomacy is the culprit nobody can argue with
# because everyone has signed that treaty at 7 a.m.
# The turn is treating the snooze as a formal agreement with
# terms, which makes the lateness sound almost contractual.
# Short enough to text, which is where excuses actually live.
# Draft notes kept with the entry:
# - Under 120 characters there is no room for a story, so the
#   excuse is one image: the alarm did its job perfectly and
#   the human is the only faulty component in the system.
# - Negotiations is the turn: snoozing becomes diplomacy, with
#   rounds, terms and a result, instead of plain laziness.
# - "Lost on points" borrows boxing scoring, which implies it
#   was close and judged, a funnier shame than a knockout.
# - Everyone has signed that 7 a.m. treaty, so the culprit is
#   one nobody can argue with, including the person hearing it.
# - Short enough to actually text, which is where excuses for
#   being late really live; 97 characters inside the gate.
# - No traffic, no cat, no weather: the opponent is a button,
#   and losing to it is the most honest shame available.
LINE = 'My alarm went off on time; I just entered negotiations with the snooze button and lost on points.'


MAX_CHARS = 120  # the competition gate: entry.txt must be 1..120 characters


def main() -> None:
    if not LINE.strip() or len(LINE) > MAX_CHARS:
        raise SystemExit("entry text violates the gate: must be 1..120 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
