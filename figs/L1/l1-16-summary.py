"""L1, Chapter 16, fig:l1-16-summary. The chapter in three pictures: the tool, the four cycles and the lake."""

import math

from _l1_16 import CODE, lake, letter, w  # noqa: F401
from bhb.figlib import figure, tint


def ring(c, x, y, a, b, color):
    """A ring of two arrows round (x, y)."""
    for t0 in (100, -80):
        c.path([(x + a * math.cos(math.radians(t0 - 160 * k / 20)), y + b * math.sin(math.radians(t0 - 160 * k / 20))) for k in range(21)],
               color=color, width=1.4, arrow="->")


@figure("l1-16-summary", size=(w(1), 2.25), panels=3, cols=3, aspect="equal",
        alt="Panel a, a box with the letter M, an arrow F in and an arrow F out. Panel b, four rings for water, carbon, nitrogen and"
            " phosphorus. The first three pass through a band of air at the top, nitrogen by a gate. The ring of phosphorus stays"
            " below. Panel c, a lake with a line across its neck, one half blue with C and N, one half green with C, N and P.")
def summary(a, b, c):
    for p in (a, b, c):
        p.view(-0.3, 6.3, -0.75, 5.3)
    a.rounded_rect(2.0, 1.9, 4.0, 3.5, 0.25, fill=tint("water", 0.8), color="ink", width=1.0)
    a.label((3.0, 2.7), "M", pos="center")
    a.arrow((0.3, 2.7), (1.9, 2.7), color="accent", width=1.4)
    a.arrow((4.1, 2.7), (5.7, 2.7), color="accent", width=1.4)
    a.label((1.05, 2.8), "F", pos="above", color="accent")
    a.label((4.85, 2.8), "F", pos="above", color="accent")
    a.text((3.0, 0.75), r"mean stay $M/F$", pos="center", size="footnotesize")
    a.caption = "the tool"
    b.polygon([(-0.2, 3.6), (6.2, 3.6), (6.2, 5.1), (-0.2, 5.1)], fill=tint("water", 0.85), color=None)
    b.segment((-0.2, 3.6), (6.2, 3.6), color="ink", width=0.8)
    b.text((3.0, 4.72), "air", pos="center", size="footnotesize")
    for k, (name, color) in enumerate((("H$_2$O", "water"), ("C", "ink"), ("N", "ink"), ("P", "accent"))):
        x, top = 0.55 + 1.63 * k, 4.3 if k < 3 else 3.1
        ring(b, x, (top + 1.0) / 2, 0.55, (top - 1.0) / 2, color)
        b.text((x, 0.35), name, pos="center", size="footnotesize")
    x = 0.55 + 1.63 * 2
    b.segment((x - 0.85, 3.6), (x + 0.85, 3.6), color="ink", width=3.0)
    b.caption = "the four cycles"
    lake(c, 3.0, 2.45, 0.78, width=0.8, lower=tint("water", 0.3))
    for x, y, name in ((3.62, 3.20, "C"), (4.42, 3.42, "N"), (5.22, 3.60, "P"), (1.10, 1.50, "C"), (1.95, 1.60, "N")):
        letter(c, x, y, name, r=0.32)
    c.caption = "the lake"
