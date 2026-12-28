"""E1, Chapter 4, fig:e1-04-wolves (07-new-mixtures-and-new-arrivals.md). The share of places in the genome with two
different alleles in the wolves of Scandinavia, before and after one immigrant bred (vila2003)."""

from _e1_04 import CODE, GREY, num, sheet, w, words  # noqa: F401
from bhb.figlib import figure

X0, X1, Y0, Y1 = 1.2, 12.4, 1.25, 5.5


def x(t):
    return X0 + (X1 - X0) * (t - 1982) / 14


def y(s):
    return Y0 + (Y1 - Y0) * s / 0.8


@figure("e1-04-wolves", size=(w(0.95), 6.4 / 2.54), aspect="equal",
        alt="A graph of the share of 19 places in the genome with two different alleles in a wolf, against the birth"
            " years of the wolves from 1983 to 1995. A point at 1983 stands at 0.70. A bar over the years 1985 to 1990"
            " stands at 0.49. A dashed upright line at 1991 is labelled one male arrives. A bar in the accent colour"
            " over the years 1991 to 1995 stands at 0.62. Thin whiskers of 0.03 stand on the two bars.")
def wolves(c):
    sheet(c, w(0.95) * 2.54, 6.4)
    words(c, 0.0, 6.1, "share of places with two alleles", pos="right")
    c.segment((X0, Y0), (X1, Y0), color="ink", width=1.0)
    c.segment((X0, Y0), (X0, Y1), color="ink", width=1.0)
    for s in (0, 0.2, 0.4, 0.6, 0.8):
        c.tick((X0, y(s)), (1, 0))
        num(c, X0 - 0.1, y(s), s, pos="left")
    for t in (1983, 1985, 1987, 1989, 1991, 1993, 1995):
        c.tick((x(t), Y0), (0, 1))
        num(c, x(t), Y0 - 0.05, t, pos="below")
    words(c, (X0 + X1) / 2, 0.3, "year of birth")
    for a, b, s, fill in ((1985, 1990, 0.49, GREY), (1991, 1995, 0.62, "accent")):
        lo, hi, mid = x(a - 0.4), x(b + 0.4), x((a + b) / 2)
        c.polygon([(lo, y(0)), (hi, y(0)), (hi, y(s)), (lo, y(s))], fill=fill, color="ink", width=0.7)
        c.segment((mid, y(s - 0.03)), (mid, y(s + 0.03)), color="ink", width=1.1)
        for v in (s - 0.03, s + 0.03):
            c.segment((mid - 0.12, y(v)), (mid + 0.12, y(v)), color="ink", width=1.1)
        num(c, mid, y(s + 0.03) + 0.05, f"{s:.2f}", pos="above")
    c.point((x(1983), y(0.70)), color="ink", r=2.6)
    num(c, x(1983), y(0.70) + 0.08, "0.70", pos="above")
    c.segment((x(1990.5), Y0), (x(1990.5), y(0.78)), color="ink", width=0.9, dash="dashed")
    words(c, x(1990.5) + 0.12, y(0.79), "one male arrives", pos="right")
