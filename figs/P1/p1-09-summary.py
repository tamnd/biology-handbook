"""P1, Chapter 9, fig:p1-09-summary (summary.md). The jar, the barrel and the lake with its curtain."""

from _p1_09 import GREEN, WATER, barrel, bean, halves, head, jar, roots, say, two_basins, w
from bhb.figlib import figure

W, H = w(1), 2.85


@figure("p1-09-summary", size=(W, H), aspect="equal",
        alt="Three panels. The jar: a bean plant with its roots in water; arrows for light and carbon dioxide go to the leaves, and an arrow for ions goes to the roots. The field: "
            "a barrel whose staves have different heights, with water up to the lowest one, marked P. The lake: a lake divided by a curtain, green on the side with N and P, and "
            "blue on the side with N.")
def summary(c):
    c.view(0, W, 0, H)
    x = 1.02
    jar(c, x, 0.42, 0.60, 0.80)
    roots(c, x, 1.18, 0.62, 0.46, n=8)
    bean(c, x, 1.22, 1.08, [(0.50, -1, 0.80, GREEN, "white"), (0.76, 1, 0.78, GREEN, "white"), (0.94, -1, 0.5, GREEN, "white")], first=(GREEN, 0.26), first_at=0.22)
    c.arrow((0.10, 2.34), (0.42, 2.12), color="accent", width=1.6)
    say(c, 0.02, 2.46, "light", pos="right")
    c.arrow((1.76, 1.62), (1.46, 1.70), color="ink", width=1.2, dash="dashed")
    say(c, 1.62, 1.48, "CO$_2$")
    c.arrow((0.16, 0.66), (0.82, 0.74), color="ink", width=1.4)
    say(c, 0.18, 0.52, "ions")
    barrel(c, 2.72, 0.62, 1.10, [1.0, 0.45, 0.92, 0.80], 1.25, names=("N", "P", "K", "S"))
    p = two_basins(4.40, 1.28, 0.82)
    a, b = halves(p, 4.40)
    c.polygon(a, fill=WATER, color=None)
    c.polygon(b, fill=GREEN, color=None)
    c.polygon(p, color="ink", width=1.0)
    c.path([(4.40, 1.06), (4.40, 1.50)], color="ink", width=2.4)
    say(c, 3.96, 1.30, "N")
    say(c, 4.86, 1.30, "N, P", color="white")
    for u, t, d in ((x, "The jar", "parts, no energy"), (2.72, "The field", "the shortest limits"), (4.40, "The lake", "P made it green")):
        head(c, u, H - 0.12, t)
        say(c, u, 0.14, d)
