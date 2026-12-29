"""B1, Chapter 6, fig:b1-06-monod-curve (section 3). The curve that Monod drew for E. coli on glucose, from his two numbers."""

from _b1_06 import CODE, PALE, SHADE, say, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 3.0
TOP, HALF = 1.35, 22.0


def wall(c, x, y, sugars, busy):
    """A piece of a cell membrane, 1.2 wide, with four doors. Sugars are small hexagons above it."""
    n = 4
    c.polygon([(x - 0.6, y), (x + 0.6, y), (x + 0.6, y + 0.12), (x - 0.6, y + 0.12)], fill=PALE, color="ink", width=0.7)
    for k in range(n):
        u = x - 0.45 + 0.30 * k
        c.polygon([(u - 0.07, y - 0.03), (u + 0.07, y - 0.03), (u + 0.07, y + 0.15), (u - 0.07, y + 0.15)], fill=SHADE if k in busy else "white", color="ink", width=0.8)
        if k in busy:
            c.circle((u, y + 0.06), 0.042, fill="accent", color=None)
    for u, v in sugars:
        c.circle((x + u, y + v), 0.042, fill="accent", color=None)


@figure("b1-06-monod-curve", size=(W, H), aspect="equal",
        alt="A chart with the concentration of glucose from 0 to 200 micromoles in a litre across and the growth rate from 0 to 1.5 doublings in an hour up. A "
            "curve rises steeply from zero, bends, and comes near a dashed ceiling at 1.35. Two helper lines mark the half: at 22 micromoles in a litre the rate "
            "is 0.675. Two small drawings of a cell wall with doors stand at the two ends: at the left few sugar molecules and open doors that wait, at the right "
            "many sugar molecules and all doors busy.")
def monod(c):
    c.view(0, W, 0, H)
    f = ph.Frame(c, (0, 200), (0, 1.5), box=(0.45, 0.50, W - 0.15, 2.62))
    f.axes(x="", y="", xticks=[0, 22, 50, 100, 150, 200], yticks=[0, 0.5, 1.0, 1.5], over=0.08, grid=False)
    c.path([f(0, TOP), f(200, TOP)], color="ink", width=1.0, dash="dashed")
    c.path([f(0, TOP / 2), f(HALF, TOP / 2), f(HALF, 0)], color="ink", width=1.0, dash="dashed")
    f.curve(lambda s: TOP * s / (HALF + s), 0, 200, color="accent", width=2.0)
    c.point(f(HALF, TOP / 2), color="accent", r=2.6)
    say(c, 0.02, H - 0.10, "doublings in an hour", pos="right")
    say(c, W - 0.08, 0.12, "glucose (micromoles in a litre)", pos="left")
    say(c, f(58, 0)[0], f(0, TOP)[1] + 0.12, "the ceiling", pos="center")
    say(c, f(HALF, 0)[0] + 0.10, f(0, TOP / 2)[1] - 0.05, "half of the ceiling", pos="right")
    wall(c, f(56, 0)[0], f(0, 0.07)[1], [(-0.30, 0.30), (0.28, 0.24)], {1})
    say(c, f(56, 0)[0], f(0, 0.385)[1], "most doors wait", pos="center")
    wall(c, f(158, 0)[0], f(0, 0.07)[1], [(-0.52, 0.24), (-0.38, 0.34), (-0.20, 0.23), (-0.05, 0.35), (0.12, 0.24), (0.27, 0.34), (0.42, 0.23), (0.55, 0.33)], {0, 1, 2, 3})
    say(c, f(158, 0)[0], f(0, 0.44)[1], "all doors busy", pos="center")
    assert abs(TOP * HALF / (2 * HALF) - 0.675) < 1e-9
