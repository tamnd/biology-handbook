"""F7, Chapter 15, fig:f7-15-look-instead. Six cultures in which all cells move, and three cells that a histogram cannot tell apart."""

from _f7_15 import CELL, CODE, COOL, GFP, WARM, axes, card, cell, ellipse, head, hill, inch, lines, say  # noqa: F401
from bhb.figlib import figure, tint

assert sum(COOL) / 3 == 210 and sum(WARM) / 3 == 640
LOOK = "#A9D9B5"


@figure(
    "f7-15-look-instead",
    size=(5.33, 3.3),
    alt=(
        "Two drawings. (a) Six histograms of green light, one for each culture. Three at 25 degrees peak at 210, 190 and 230, three at "
        "37 degrees at 610, 680 and 630. Each has one peak. (b) Three yeast cells with the same light: spread evenly, gathered in "
        "the nucleus, and in six spots. Below them a histogram with one peak, and arrows lead from all three cells to the same place."
    ))
def look(c):
    inch(c)
    for k, m in enumerate(COOL + WARM):
        y = 2.62 - 0.4 * k
        a = axes(c, 0.62, y, 1.72, 0.3, (30, 5000), (0, 1), xlog=True)
        warm = k > 2
        c.path(hill(a, m, 0.14, 1.0, m / 4, m * 4), closed=True, fill=tint("series2" if warm else "series1", 0.6), width=0.9)
        c.segment(a(m, 0), a(m, 1), color="ink", width=0.8, dash="dashed")
        say(c, 2.3, y + 0.14, str(m), pos="right", gap=0)
    for y, t in ((2.36, "25"), (1.16, "37")):
        c.text((0.3, y), rf"\strut {t}\,°C")
    c.segment((0.62, 1.765), (2.4, 1.765), color="light", width=0.6)
    say(c, 1.48, 0.42, "green light (units)")
    head(c, 1.3, 0.05, "(a) all cells move")
    xs = (3.3, 4.1, 4.9)
    for k, x in enumerate(xs):
        y = 2.35
        cell(c, x, y, 0.33, fill=LOOK if k == 0 else CELL)
        c.path(ellipse(x - 0.08, y + 0.03, 0.115, 0.115), closed=True, fill=GFP if k == 1 else (LOOK if k == 0 else CELL), color="muted", width=0.8)
        if k == 2:
            for u, v in ((0.12, 0.16), (0.21, 0.03), (0.1, -0.03), (0.13, -0.16), (-0.03, -0.17), (-0.18, -0.12)):
                c.circle((x + u, y + v), 0.034, fill=GFP, color=None)
        c.arrow((x, 1.98), (4.1 + (x - 4.1) * 0.06, 1.62), color="muted", width=1.0)
        say(c, x, 2.84, ("even", "nucleus", "spots")[k])
    a = axes(c, 3.1, 0.6, 2.0, 0.95, (30, 5000), (0, 1.05), xlog=True)
    c.path(hill(a, 387, 0.16, 0.9, 80, 1900), closed=True, fill=tint("plastid", 0.6), width=1.0)
    say(c, 4.1, 0.42, "green light (units)")
    head(c, 4.1, 0.05, "(b) three cells, one place")
