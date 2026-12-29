"""B1, Chapter 7, fig:b1-07-luck (section 3). (a) The 400 squares of Student (1907) and the pattern of Poisson. (b) Two errors of a plate count."""

import math

import numpy as np

from _b1_07 import PALE, Scale, frame, head, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.75
SQUARES = (0, 20, 43, 53, 86, 70, 54, 37, 18, 10, 5, 2, 2)       # the squares with 0, 1, ... 12 cells
MEAN = 4.68
FIELD, NEAR = 41.0, 1.0                                         # mm: the radius of the plate, and the distance at which two colonies look like one


def hidden(n, times=60):
    """The share of n colonies, in percent, that an eye misses when each group of near ones is taken for one. Random places, a fixed seed."""
    rng = np.random.default_rng(1000 + n)
    lost = 0
    for _ in range(times):
        r, t = FIELD * np.sqrt(rng.random(n)), 2 * math.pi * rng.random(n)
        p = np.stack([r * np.cos(t), r * np.sin(t)], axis=1)
        near = ((p[:, None] - p[None]) ** 2).sum(axis=2) < NEAR ** 2
        todo, groups = set(range(n)), 0
        while todo:
            groups += 1
            front = [todo.pop()]
            while front:
                new = [k for k in np.flatnonzero(near[front.pop()]) if k in todo]
                todo.difference_update(new)
                front += new
        lost += n - groups
    return 100 * lost / (n * times)


@figure("b1-07-luck", size=(W, H), aspect="equal",
        alt="Two panels. Panel a, a bar chart: the horizontal axis is the number of yeast cells in a square, from 0 to 12, and the vertical axis the number "
            "of squares, from 0 to 90. The bars have the heights 0, 20, 43, 53, 86, 70, 54, 37, 18, 10, 5, 2 and 2. Dots for the calculated numbers lie "
            "close to the bar tops. Panel b, a graph: the horizontal axis is the number of colonies on a plate, from 10 to 1,000, and the vertical axis the "
            "error in percent, from 0 to 35. One curve, chance, falls from 32 at 10 to 3 at 1,000. The other curve, colonies that hide others, rises from "
            "near 0 to 26. The range from 30 to 300 is shaded.")
def luck(c):
    c.view(0, W, 0, H)
    # (a) the squares of Student
    sx, sy = Scale(-0.7, 12.7, 0.44, 2.52), Scale(0, 90, 0.52, 2.20)
    head(c, 0.02, H - 0.10, "(a)", pos="right")
    say(c, 0.26, H - 0.10, "squares", pos="right")
    for k, n in enumerate(SQUARES):
        if n:
            c.polygon([(sx(k - 0.40), sy(0)), (sx(k + 0.40), sy(0)), (sx(k + 0.40), sy(n)), (sx(k - 0.40), sy(n))], fill=tint("accent", 0.60), color="accent", width=0.7)
        dot = 400 * math.exp(-MEAN) * MEAN ** k / math.factorial(k)
        c.circle((sx(k), sy(dot)), 0.030, fill="ink", color="white", width=0.4)
    frame(c, sx, sy, [(k, str(k)) for k in range(0, 13, 2)], [(v, str(v)) for v in (0, 30, 60, 90)])
    say(c, (sx.p0 + sx.p1) / 2, 0.16, "yeast cells in a square")
    say(c, 1.86, 2.10, "bars: counted", pos="right")
    say(c, 1.86, 1.92, "dots: Poisson", pos="right")
    # (b) the two errors of a plate
    tx, ty = Scale(10, 1000, 3.22, 5.18, log=True), Scale(0, 35, 0.52, 2.20)
    head(c, 2.86, H - 0.10, "(b)", pos="right")
    say(c, 3.10, H - 0.10, "error in percent", pos="right")
    c.polygon([(tx(30), ty(0)), (tx(300), ty(0)), (tx(300), ty(35)), (tx(30), ty(35))], fill=PALE, color=None)
    ns = np.geomspace(10, 1000, 80)
    c.curve([(tx(n), ty(100 / math.sqrt(n))) for n in ns], color="accent", width=1.8)
    c.spline([(tx(n), ty(hidden(n))) for n in (10, 30, 60, 100, 180, 300, 450, 600, 800, 1000)], color="ink", width=1.8)
    frame(c, tx, ty, [(n, lab) for n, lab in ((10, "10"), (30, "30"), (100, "100"), (300, "300"), (1000, "1,000"))], [(v, str(v)) for v in (0, 10, 20, 30)])
    say(c, tx(100), 0.16, "colonies on a plate")
    say(c, tx(33), ty(27.5), "chance", pos="right", color="accent")
    say(c, tx(235), ty(20), "hidden", pos="left")
    say(c, tx(235), ty(16.6), "colonies", pos="left")


assert sum(SQUARES) == 400 and math.isclose(MEAN, sum(k * n for k, n in enumerate(SQUARES)) / 400, abs_tol=0.005)
