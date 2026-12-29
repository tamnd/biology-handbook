"""P1, Chapter 9, fig:p1-09-leave-one-out (02-growing-a-plant-in-mineral-water.md). One element is left out and then given back, in four panels."""

from _p1_09 import GREEN, PALE, SICK, bean, jar, roots, say, w
from bhb.figlib import figure

PANELS = 4
W, H = w(1), 2.72
PW = W / PANELS
Y = 0.55


def plant(c, x, kind, y=Y):
    jar(c, x, y, 0.50, 0.66)
    if kind == "seedling":
        roots(c, x, y + 0.63, 0.40, 0.30, n=5, width=0.8)
        bean(c, x, y + 0.66, 0.36, [], first=(GREEN, 0.20), first_at=0.72)
    if kind == "large":
        roots(c, x, y + 0.63, 0.50, 0.40, n=8, width=0.8)
        bean(c, x, y + 0.66, 1.20, [(0.46, -1, 0.72, GREEN, "white"), (0.70, 1, 0.70, GREEN, "white"), (0.90, -1, 0.52, GREEN, "white")], first=(GREEN, 0.23), first_at=0.22)
    if kind == "small":
        roots(c, x, y + 0.63, 0.44, 0.34, n=6, width=0.8)
        bean(c, x, y + 0.66, 0.50, [(0.82, 1, 0.42, SICK, "plastid")], first=(SICK, 0.20), first_at=0.42)
    if kind == "healed":
        roots(c, x, y + 0.63, 0.50, 0.38, n=8, width=0.8)
        bean(c, x, y + 0.66, 0.86, [(0.52, 1, 0.42, SICK, "plastid"), (0.72, -1, 0.60, GREEN, "white"), (0.90, 1, 0.52, GREEN, "white")], first=(SICK, 0.20), first_at=0.25)


@figure("p1-09-leave-one-out", size=(W, H), aspect="equal",
        alt="Four panels. (a) A tray of sand with four bean seedlings that look alike. (b) Two jars, one seedling in each, marked all and no N. (c) The plant in the jar with "
            "all is tall and dark green, and the plant without N is small and pale. (d) Two plants without N; the one that got N has new dark green leaves, and the other "
            "is still small and pale.")
def leave_one_out(c):
    c.view(0, W, 0, H)
    for k in range(1, 4):
        c.path([(k * PW, 0.08), (k * PW, H - 0.10)], color="light", width=0.8)
    x = PW / 2
    c.polygon([(x - 0.54, Y), (x + 0.54, Y), (x + 0.58, Y + 0.26), (x - 0.58, Y + 0.26)], fill=PALE, color="ink", width=1.0)
    for k in range(4):
        u = x - 0.405 + 0.27 * k
        bean(c, u, Y + 0.26, 0.40, [], first=(GREEN, 0.12), first_at=0.80)
    pairs = [(1, ("seedling", "seedling"), ("all", "no N")), (2, ("large", "small"), ("all", "no N")), (3, ("healed", "small"), ("N back", "no N"))]
    for k, kinds, names in pairs:
        for m, kind, t in zip((-1, 1), kinds, names, strict=True):
            plant(c, (k + 0.5) * PW + m * 0.31, kind)
            say(c, (k + 0.5) * PW + m * 0.31, Y - 0.13, t)
    for k, t in enumerate(("(a)~all alike", "(b)~one lacks N", "(c)~weeks later", "(d)~N given back")):
        say(c, (k + 0.5) * PW, 0.14, t)
