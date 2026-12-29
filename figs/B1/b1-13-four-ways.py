"""B1, Chapter 13, fig:b1-13-four-ways (section 6). Four roots of a difference between the microbes of two groups."""

from _b1_13 import FAINT, dish, in_bed, oval, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.3
VX, VY = 2.55, 1.22


def plate(c, x, y):
    c.polygon(oval(x, y, 0.33, 0.13), fill="white", color="ink", width=0.9)
    c.polygon(oval(x, y, 0.21, 0.075), fill=FAINT, color="ink", width=0.6)
    for dx, dy in ((-0.07, 0.01), (0.03, 0.03), (0.09, -0.01), (-0.01, -0.02)):
        c.circle((x + dx, y + dy), 0.035, fill="ink", color="white", width=0.4)


@figure("b1-13-four-ways", size=(W, H), aspect="equal", panels=4, cols=2,
        alt="Four panels, each with a dish of bacteria and a person in bed. Panel a: an arrow from the bacteria to the person. Panel b: an arrow from the person to "
            "the bacteria. Panel c: a plate with food above, with an arrow to each. Panel d: two small groups of dots drawn from one bowl, and no arrow.")
def ways(a, b, d, e):
    for c in (a, b, d, e):
        c.view(0, VX, 0, VY)
    for c, y in ((a, 0.60), (b, 0.60), (d, 0.36), (e, 0.36)):
        dish(c, 0.45, y, 0.34)
        in_bed(c, 1.98, y, 0.98)
    a.arrow((0.90, 0.60), (1.36, 0.60), color="accent", width=2.2)
    a.caption = "cause"
    b.arrow((1.36, 0.60), (0.90, 0.60), color="accent", width=2.2)
    b.caption = "reverse cause"
    plate(d, 1.22, 1.02)
    d.arrow((0.92, 0.92), (0.66, 0.66), color="accent", width=2.2)
    d.arrow((1.52, 0.92), (1.78, 0.66), color="accent", width=2.2)
    d.caption = "shared cause"
    c = e
    c.polygon(sh.spline([(0.98, 1.10), (1.02, 0.88), (1.22, 0.80), (1.42, 0.88), (1.46, 1.10)], 8), fill="white", color="ink", width=1.0)
    c.polygon(oval(1.22, 1.10, 0.24, 0.055), fill=FAINT, color="ink", width=0.9)
    for k, (x, y) in enumerate([(1.10, 1.10), (1.17, 1.115), (1.24, 1.095), (1.31, 1.115), (1.36, 1.10)]):
        c.circle((x, y), 0.022, fill="accent" if k in (1, 4) else "white", color="ink", width=0.5)
    for x, dark in ((0.45, (0, 2, 4)), (1.98, (1,))):
        for k, (u, v) in enumerate([(-0.18, 0.0), (-0.09, 0.0), (0.0, 0.0), (0.09, 0.0), (0.18, 0.0)]):
            c.circle((x + u, 0.94 + v), 0.036, fill="accent" if k in dark else "white", color="ink", width=0.6)
    e.caption = "chance"
