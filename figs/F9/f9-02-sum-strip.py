"""F9, Chapter 2, fig:f9-02-sum-strip. Harvey's sum with his smallest value, in four steps."""

from _f9_02 import CODE, rect, w, words  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4
ROOM_DRACHMS, STROKE = 2 * 8, 1
STROKES = 1000
POUNDS = STROKES * STROKE / (8 * 12)
SHEEP = 4
assert round(POUNDS, 1) == 10.4
R = 1.45
r = R * (STROKE / ROOM_DRACHMS) ** (1 / 3)      # the ball of one drachm beside the ball of two ounces


@figure("f9-02-sum-strip", size=(w(1), 2.15), panels=4, cols=4, aspect="equal",
        alt="Four panels. Panel a, the room: a large round chamber, 2 ounces. Panel b, one stroke: a small red ball "
            "inside the outline of the chamber, 1 drachm. Panel c, half an hour: a grid of ten by ten squares, each "
            "for ten strokes, 1,000 strokes. Panel d, the sum in pounds: a red bar of 10.4 for the heart beside a grey"
            " bar of 4 for a sheep.")
def strip(a, b, c, d):
    for p in (a, b, c, d):
        p.view(0, 4.8, 0, 5.4)
    a.circle((2.4, 3.1), R, color="ink", width=2.4, fill=tint("accent", 0.7))
    words(a, 2.4, 0.5, ["2 ounces"], color="ink")
    b.circle((2.4, 3.1), R, color="muted", width=1.2, fill="white")
    b.circle((2.4, 3.1), r, color="ink", width=1.0, fill="accent")
    words(b, 2.4, 0.5, ["1 drachm"], color="ink")
    for i in range(10):
        for j in range(10):
            x, y = 0.9 + 0.3 * i, 1.6 + 0.3 * j
            rect(c, x + 0.03, y + 0.03, x + 0.27, y + 0.27, fill="accent", color="accent", width=0.3)
    words(c, 2.4, 0.5, ["1,000 strokes"], color="ink")
    k = 3.4 / POUNDS
    for x, v, t, f in ((1.4, POUNDS, "10.4", "accent"), (3.4, SHEEP, "4", "muted")):
        rect(d, x - 0.55, 1.1, x + 0.55, 1.1 + k * v, fill=f)
        words(d, x, 1.1 + k * v + 0.4, [t], color="ink")
    d.segment((0.5, 1.1), (4.3, 1.1), color="ink", width=1.0)
    words(d, 1.4, 0.5, ["heart"], color="ink")
    words(d, 3.4, 0.5, ["sheep"], color="ink")
    for p, t in zip((a, b, c, d), ("the room", "one stroke", "half an hour", "the sum, in pounds")):
        p.caption = t
