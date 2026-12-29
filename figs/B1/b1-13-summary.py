"""B1, Chapter 13, fig:b1-13-summary (summary.md). The count, the partners and the study on one page."""

from _b1_13 import GREY, SHADE, SOFT, aphid, oval, rod, say, squid, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.55
VX, VY = 1.70, 2.05


@figure("b1-13-summary", size=(W, H), aspect="equal", panels=3, cols=3,
        alt="Three panels. The count: a balance with 30 trillion human cells and 38 trillion bacteria, nearly level. The partners: a squid with an arrow from the "
            "sea, and an aphid with an arrow from mother to young. The study: two groups of dots with a question mark, and the words cause, reverse cause, shared "
            "cause, chance.")
def summary(a, b, d):
    for c in (a, b, d):
        c.view(0, VX, 0, VY)
    c = a
    c.path([(0.85, 0.42), (0.85, 1.42)], color="ink", width=2.0)
    c.path([(0.55, 0.42), (1.15, 0.42)], color="ink", width=2.4)
    c.path([(0.36, 1.46), (1.34, 1.38)], color="ink", width=2.0)
    for x, y in ((0.36, 1.46), (1.34, 1.38)):
        c.path([(x - 0.24, y - 0.50), (x, y), (x + 0.24, y - 0.50)], color="ink", width=0.7)
        c.polygon(sh.spline([(x - 0.29, y - 0.50), (x - 0.15, y - 0.60), (x + 0.15, y - 0.60), (x + 0.29, y - 0.50)], 6), fill=SHADE, color="ink", width=0.9)
    for k in range(5):
        c.circle((0.21 + 0.075 * k, 1.005), 0.036, fill=GREY, color="ink", width=0.4)
        rod(c, 1.18 + 0.08 * k, 0.925, 0.075, 0.042, 60)
    for k in range(3):
        c.circle((0.285 + 0.075 * k, 1.07), 0.036, fill=GREY, color="ink", width=0.4)
    for k in range(4):
        rod(c, 1.22 + 0.08 * k, 0.985, 0.075, 0.042, 60)
    say(c, 0.36, 1.68, "30 trillion")
    say(c, 0.36, 1.84, "human cells")
    say(c, 1.32, 1.68, "38 trillion")
    say(c, 1.32, 1.84, "bacteria")
    c.caption = "the count"
    c = b
    squid(c, 1.05, 1.62, 1.05)
    rod(c, 0.18, 1.36, 0.10, 0.05, 20)
    rod(c, 0.30, 1.24, 0.10, 0.05, 80)
    c.arrow((0.32, 1.38), (0.62, 1.50), color="accent", width=1.8)
    say(c, 0.85, 1.12, "from the sea")
    aphid(c, 0.62, 0.62, 1.02, fill=SOFT)
    aphid(c, 1.44, 0.46, 0.42, fill=SOFT, detail=False)
    c.arrow((0.98, 0.76), (1.36, 0.60), color="accent", width=1.8)
    say(c, 0.85, 0.16, "from the mother")
    c.caption = "the partners"
    c = d
    P = [(0, 0.16), (-0.14, 0.05), (0.14, 0.05), (-0.08, -0.12), (0.09, -0.12)]
    for x, dark in ((0.36, (0, 3, 4)), (1.34, (1,))):
        c.polygon(oval(x, 1.62, 0.30, 0.31), fill="white", color=tint("ink", 0.5), width=0.8)
        for k, (u, v) in enumerate(P):
            c.circle((x + u, 1.62 + v), 0.055, fill="accent" if k in dark else "white", color="ink", width=0.7)
    c.text((0.85, 1.62), r"\textbf{?}")
    for k, t in enumerate(("cause", "reverse cause", "shared cause", "chance")):
        say(c, 0.85, 1.08 - 0.25 * k, t)
    c.caption = "the study"
