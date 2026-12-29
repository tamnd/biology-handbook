"""F9, Chapter 14, fig:f9-14-summary. The chapter in four pictures: near or far, the clues, the gap, the names."""

import math

from _f9_14 import CODE, rect, w, words  # noqa: F401
from bhb.figlib import figure, tint


@figure("f9-14-summary", size=(w(1), 3.55), panels=4, cols=2, aspect="equal",
        alt="Four panels. Panel a: a dot for the event, a near dot and a far dot. Panel b: four clues with arrows "
            "to the year 1826. Panel c: a page with a gap. Panel d: a page with one name at the top and several "
            "at the foot.")
def summary(a, b, c, d):
    for p in (a, b, c, d):
        p.view(0, 7.8, 0, 4.5)
    a.segment((0.4, 2.4), (7.4, 2.4), color="muted", width=1.2)
    for x, lines, fill in ((1.0, ["event"], "accent"), (2.7, ["near"], "ink"), (6.8, ["far"], "white")):
        a.circle((x, 2.4), 0.18, color="ink", width=1.0, fill=fill)
        words(a, x, 1.65, lines, color="ink")
    a.path([(2.6, 2.65), (2.3, 3.1), (1.4, 3.1), (1.08, 2.7)], color="ink", width=1.3, arrow="->")
    a.path([(6.7, 2.65), (6.2, 3.9), (1.2, 3.9), (0.95, 2.7)], color="muted", width=1.3, dash="dashed", arrow="->")
    a.caption = "Near or far"
    for x, y, lines in ((1.15, 3.85, ["stamp"]), (6.65, 3.85, ["weekday"]), (1.15, 0.6, ["book"]), (6.65, 0.6, ["person"])):
        words(b, x, y, lines, color="ink")
        dx, dy = 3.9 - x, 2.2 - y
        n = math.hypot(dx, dy)
        b.arrow((x + 0.38 * dx, y + 0.25 * dy), (3.9 - 1.15 * dx / n, 2.2 - 0.95 * dy / n), color="ink", width=1.4)
    b.circle((3.9, 2.2), 0.8, color="accent", width=1.8, fill=tint("accent", 0.8))
    b.text((3.9, 2.2), "1826", pos="center", size="small", color="ink")
    b.caption = "Independent clues"
    rect(c, 0.6, 0.3, 3.4, 4.2)
    rect(c, 0.6, 1.55, 3.4, 2.85, fill=tint("accent", 0.72), color="accent", width=0.9)
    for y in (3.75, 3.3, 1.15, 0.7):
        c.segment((0.95, y), (3.05 if y != 0.7 else 2.2, y), color="muted", width=1.8)
    words(c, 5.6, 2.2, ["Would this", "source have", "spoken?"], step=0.6, color="ink")
    c.caption = "A gap"
    rect(d, 0.6, 0.3, 3.4, 4.2)
    d.segment((1.2, 3.75), (2.8, 3.75), color="ink", width=2.8)
    for y in (3.15, 2.75, 2.35, 1.95):
        d.segment((0.95, y), (3.05, y), color="muted", width=1.6)
    for x0 in (0.95, 1.7, 2.45):
        for y in (1.25, 0.8):
            d.segment((x0, y), (x0 + 0.55, y), color="accent", width=2.4)
    words(d, 6.0, 3.75, ["signed"], color="ink")
    words(d, 6.0, 1.02, ["thanked"], color="ink")
    d.segment((3.6, 3.75), (4.6, 3.75), color="muted", width=0.9)
    d.segment((3.6, 1.02), (4.6, 1.02), color="muted", width=0.9)
    d.caption = "The names"
