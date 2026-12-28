"""F12, Chapter 2, fig:f12-02-neighbours (section 4). One ripe banana starts two green ones in a paper bag."""

from _f12_02 import FAINT, GREEN, RIPE, banana, put, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

PANELS = 3
W, H = w(1), 2.22


def bag(c):
    top = [(-0.74 + 0.148 * i, 0.72 + (0.05 if i % 2 else 0.0)) for i in range(11)]
    c.polygon([(-0.70, -0.62), (0.70, -0.62)] + top[::-1], fill=FAINT, color="ink", width=1.3)
    c.path([(-0.70, -0.62), (-0.60, -0.50), (0.60, -0.50), (0.70, -0.62)], color="ink", width=0.7)


def gas(c, spots):
    for p in spots:
        c.circle(p, 0.019, fill="accent", color=None)


NEAR = [(-0.52, 0.60), (-0.24, 0.60), (0.0, 0.50), (0.16, 0.62), (0.40, 0.54), (-0.56, 0.34), (0.56, 0.32)]
FAR = [(-0.60, 0.02), (-0.36, 0.08), (0.04, 0.08), (0.36, 0.06), (0.61, -0.02), (-0.62, -0.46), (0.02, -0.42), (0.62, -0.40), (-0.30, -0.44), (0.32, -0.44)]
MORE = [(-0.10, 0.62), (0.28, 0.46), (-0.66, 0.50), (0.60, 0.58), (0.01, -0.32), (-0.66, -0.26), (0.66, -0.30), (0.18, 0.0), (-0.20, 0.02), (-0.50, 0.14), (0.50, 0.14)]


@figure("f12-02-neighbours", size=(W, H), aspect="equal", panels=PANELS, cols=3,
        alt="Three panels, each with a paper bag cut open. Panel a: one yellow banana gives off small dots of gas; two green bananas lie beside it. Panel b: the "
            "dots fill the bag and touch the green bananas. Panel c: all three bananas are yellow and all give off dots.")
def neighbours(a, b, d):
    for c, kids, dots in ((a, GREEN, NEAR), (b, GREEN, NEAR + FAR), (d, RIPE, NEAR + FAR + MORE)):
        c.view(-0.80, 0.80, -0.66, 0.84)
        bag(c)
        banana(c, put(0.0, 0.31, 0.78), RIPE)
        banana(c, put(-0.32, -0.24, 0.62), kids)
        banana(c, put(0.34, -0.24, 0.62), kids)
        gas(c, dots)
    a.caption, b.caption, d.caption = "one is ripe", "the signal arrives", "they answer"
