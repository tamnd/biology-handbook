"""F3, Chapter 7, fig:chapter-map. The six stops of the chapter."""

from _f3_07 import CODE, cross_mark, push, tick_mark, w  # noqa: F401
from bhb.figlib import figure

STOPS = [
    (1.0, "The arrow and\nits electrons"),
    (3.0, "Nucleophile and\nelectrophile"),
    (5.1, "A bond made\nand broken"),
    (7.1, "Three arrows,\nthree meanings"),
    (9.1, "Rules for a\nwrong arrow"),
    (11.1, "Reading a\nmechanism"),
]

ALT = ("A path with six stops, left to right. The arrow that follows the electrons, a single curved arrow. The"
       " nucleophile and the electrophile, a full dot meeting an empty circle. A bond made and a bond broken, one"
       " arrow forming a bond and one breaking a bond. Three arrows, three meanings, a curved arrow above a"
       " double-headed arrow above a pair of equilibrium half-arrows. Rules that forbid a wrong arrow, a tick beside"
       " a cross. Reading a mechanism, two linked steps with a dip between them. The last stop is drawn a little"
       " larger.")


@figure("f3-07-chapter-map", size=(w(0.95), 2.5), aspect="auto", alt=ALT)
def chapter_map(c):
    y = 1.3
    c.path([(0.4, y), (11.7, y)], color="light", width=1.2)
    for i, (x, label) in enumerate(STOPS):
        r = 0.42 if i < 5 else 0.52
        c.circle((x, y), r, color="ink", width=0.9, fill="white")
        c.text((x, y - r - 0.34), label.replace("\n", " "), pos="center", size="footnotesize", color="ink")
        if i < len(STOPS) - 1:
            c.arrow((x + r + 0.04, y), (STOPS[i + 1][0] - r - 0.08, y), color="muted", width=0.8)
    # stop 1: a single curved arrow
    push(c, (0.78, y - 0.05), (1.0, y + 0.2), (1.22, y - 0.02), color="accent", width=0.7)
    # stop 2: a full dot meeting an empty circle
    c.point((2.82, y), color="ink", r=2.0)
    c.circle((3.2, y), 0.1, color="ink", width=0.7, fill="white")
    # stop 3: a bond made and a bond broken
    c.path([(4.82, y - 0.1), (4.82, y + 0.12)], color="ink", width=0.9)
    c.path([(5.3, y - 0.1), (5.3, y + 0.12)], color="muted", width=0.9, dash="dashed")
    # stop 4: three stacked arrows
    for dy in (0.13, 0.0, -0.13):
        c.path([(6.9, y + dy), (7.3, y + dy)], color="accent", width=0.6,
               arrow="->" if dy > 0 else ("<->" if dy == 0 else ""))
    # stop 5: a tick beside a cross
    tick_mark(c, 8.92, y, s=0.12)
    cross_mark(c, 9.28, y, s=0.1)
    # stop 6: two linked steps with a dip
    c.spline([(10.74, y - 0.14), (10.98, y + 0.14), (11.1, y - 0.06), (11.22, y + 0.14), (11.46, y - 0.14)],
             color="ink", width=0.8)
