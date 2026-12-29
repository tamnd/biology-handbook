"""F5, Chapter 7, fig:f5-07-pulse. An empty cell of the strong loop gets a signal of 30 copies per hour for 1, 1.5, 2
or 4 hours. Solved with the classical Runge-Kutta method in steps of 0.01 hours. The numbers are made up.
"""

from _f5_07 import CODE, G, STRONG, Plot, making, w  # noqa: F401
from bhb.figlib import figure


def run(length, end=20.0, h=0.01):
    x, out = 0.0, [(0.0, 0.0)]
    for i in range(round(end / h)):
        s = 30.0 if i * h < length - 1e-9 else 0.0

        def f(v):
            return s + making(v, STRONG) - G * v
        a = f(x)
        b = f(x + h * a / 2)
        d = f(x + h * b / 2)
        e = f(x + h * d)
        x += h * (a + 2 * b + 2 * d + e) / 6
        out.append(((i + 1) * h, x))
    return out


@figure("f5-07-pulse", size=(w(0.95), 3.1), aspect="equal",
        alt="Copies in the cell against hours, from 0 to 20. Four curves rise together from zero and part when their"
            " signal ends, after 1, 1.5, 2 and 4 hours. A dotted level marks the border at 50 copies. The first two"
            " curves stay below it and fall to zero. The other two pass it and go up to 200.")
def pulse(c):
    c.view(0, w(0.95), 0, 3.1)
    pl = Plot(c, 0.45, 0.48, 4.0, 2.3, 0, 20, 0, 210)
    pl.axes((0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20), (50, 100, 150, 200), "hours", "copies in the cell")
    pl.line([(0, 50), (20, 50)], color="ink", width=0.6, dash="dotted")
    c.text((pl.x(20), pl.y(50) + 0.11), "\\strut border", pos="left", gap=0)
    for length, up in ((1, 0), (1.5, 0), (2, 1), (4, 1)):
        pts = run(length)
        pl.line(pts[::10], color="accent" if up else "ink", width=1.3 if up else 0.9)
        c.point(pl.p(*pts[round(length * 100)]), color="accent" if up else "ink", hollow=True, r=2.2)
    c.text((pl.x(6.7), pl.y(181)), "\\strut 4 h", pos="left", gap=0, color="accent")
    c.text((pl.x(10.9), pl.y(130)), "\\strut 2 h", pos="right", gap=0, color="accent")
    c.text((pl.x(5.6), pl.y(25)), "\\strut 1.5 h", pos="right", gap=0)
    c.text((pl.x(1.5), pl.y(8.5)), "\\strut 1 h", pos="center")
