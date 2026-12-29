"""F5, Chapter 4, fig:f5-04-growth-parabola (03-reading-the-logistic-equation.md). Growth of the dish against the number
of fronds, with the arrows of the direction."""

from _f5_04 import CODE, axes, line, marks, sheet, w, words  # noqa: F401
from bhb.figlib import figure

SIZE = (w(0.95), 2.85)
R, K = 0.4, 200


@figure("f5-04-growth-parabola", size=SIZE,
        alt="A graph. The horizontal axis is the number of fronds from 0 to 260, the vertical axis the growth of the dish"
            " in fronds per day from minus 30 to 25. An arch-shaped curve starts at zero, climbs to a top of 20 at 100"
            " fronds, comes down to zero at 200 and goes below zero after that. An open circle stands at zero, a filled"
            " circle at 200, marked K. Arrows point to the right between them and to the left above 200.")
def parabola(c):
    sheet(c, *SIZE)
    f = axes(c, (0, 260), (-30, 25), (0.5, 0.5, 4.7, 2.4), marks(0, 50, 100, 150, 200, 250),
             [(v, f"${v}$") for v in (-30, -20, -10, 0, 10, 20)], "fronds in the dish", "growth of the dish, fronds per day")
    c.segment(f(0, 0), f(260, 0), color="muted", width=0.6)
    c.segment(f(100, -30), f(100, 20), color="muted", width=0.6, dash="dashed")
    line(c, f, lambda n: R * n * (1 - n / K), 0, 258.5, color="accent", width=1.3)
    for a, b in ((12, 48), (56, 92), (108, 144), (152, 188), (254, 218)):
        c.segment(f(a, -3.6), f(b, -3.6), color="ink", width=1.2, arrow="->")
    c.point(f(0, 0), hollow=True, r=2.6)
    c.point(f(K, 0), r=2.6)
    c.point(f(100, 20), color="accent", r=1.8)
    words(c, *f(204, 4.2), "$K$", pos="right")
    words(c, *f(100, 23.2), "$rK/4$")
    words(c, *f(103, -16), "half of $K$", pos="right")
