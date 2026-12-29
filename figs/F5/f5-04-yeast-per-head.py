"""F5, Chapter 4, fig:f5-04-yeast-per-head (02-yeast-in-a-flask.md). Growth for each unit of yeast against the amount,
from the readings of Carlson, with the straight line of least squares."""

from _f5_04 import CODE, axes, marks, sheet, w, words, yeast  # noqa: F401
from bhb.figlib import figure

SIZE = (w(0.95), 2.75)


@figure("f5-04-yeast-per-head", size=SIZE,
        alt="A graph with 18 dots. The horizontal axis is the mean amount of yeast in the hour, from 0 to 700. The"
            " vertical axis is growth for each unit of yeast per hour, from 0 to 0.7. The dots begin between 0.40 and"
            " 0.62 at small amounts and fall towards the lower right, with 0.38 at 216, 0.23 at 396 and close to zero"
            " from 640 on. A straight line falls from 0.53 at zero to zero at 666. Its two ends are marked r and K.")
def per_head(c):
    sheet(c, *SIZE)
    f = axes(c, (0, 700), (0, 0.7), (0.5, 0.5, 4.7, 2.3), marks(*range(0, 701, 100)),
             [(v / 10, f"{v / 10:g}") for v in range(0, 8)], "yeast, mean amount in the hour",
             "growth for each unit, per hour")
    _, n = yeast()
    xs = [(a + b) / 2 for a, b in zip(n, n[1:])]
    ys = [(b - a) / x for a, b, x in zip(n, n[1:], xs)]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    r = my - slope * mx
    k = -r / slope
    c.segment(f(0, r), f(k, 0), color="accent", width=1.2)
    for x, y in zip(xs, ys):
        c.point(f(x, y), r=1.7)
    c.point(f(0, r), color="accent", r=1.5)
    c.point(f(k, 0), color="accent", r=1.5)
    words(c, *f(28, 0.568), "$r$", pos="center", color="accent")
    words(c, *f(k, 0.075), "$K$", pos="center", color="accent")
