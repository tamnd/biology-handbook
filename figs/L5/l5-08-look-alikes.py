"""L5, Chapter 8, fig:l5-08-look-alikes (02-one-mark-each.md). Three pairs of insects that look alike, with the marks in the accent."""

from _l5_08 import CODE, ant, beetle, fly, head, put, shield_bug, termite, w, wasp  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.55
XS = [0.89, 2.68, 4.42]


@figure("l5-08-look-alikes", size=(W, H), aspect="equal",
        alt="Six drawings in three columns, marks in red. Wasp with a narrow waist and long feelers; below it a hoverfly with one pair of wings and stubs for feelers, both with dark "
            "bands. Beetle with a straight line down its back; below it a shield bug with crossed wing tips. Ant with bent feelers and a narrow waist; below it a termite with "
            "straight beaded feelers and no waist.")
def look_alikes(c):
    c.view(0, W, 0, H)
    for x in (1.81, 3.55):
        c.segment((x, 0.08), (x, H - 0.08), color="muted", width=0.6)
    top, low = H - 0.83, 0.95
    wasp(c, put(XS[0], top, 0.94), hot=("waist", "feelers"))
    fly(c, put(XS[0], low, 0.92), hot=("wings", "feelers"), bands=True)
    beetle(c, put(XS[1], top - 0.02, 1.08), hot=("line",))
    shield_bug(c, put(XS[1], low - 0.02, 1.08), hot=("cross",))
    ant(c, put(XS[2], top - 0.07, 1.04), hot=("waist", "feelers"))
    termite(c, put(XS[2], low - 0.07, 1.04), hot=("waist", "feelers"))
    for x, a, b in zip(XS, ("wasp", "beetle", "ant"), ("hoverfly", "shield bug", "termite"), strict=True):
        head(c, x, top - 0.75, a)
        head(c, x, low - 0.78, b)
