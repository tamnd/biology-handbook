"""F6, Chapter 15, fig:f6-15-one-or-three (04-one-slope-or-three.md). One formula, one line; a second formula, three lines."""

from _f6_15 import KINDS, HUE, birds, code, lines, mark, say, w
from bhb.figlib import figure

W, H = w(1), 3.30
L = lines()


@figure("f6-15-one-or-three", size=(W, H), aspect="equal",
        alt="Two plots of the same 342 penguins, flipper length from 170 to 230 mm to the right and body mass from 3,000 to "
            "6,000 g upwards. Left, one dark line through all points, 49.7 g for 1 mm. Right, three lines, each only as long "
            "as its species: Adelie 32.8, Chinstrap 34.6 and Gentoo 54.6 g for 1 mm. The Gentoo line is the steepest.")
def one_or_three(c):
    c.view(0, W, 0, H)
    y0, wide, tall = 0.74, 2.06, 2.10
    for x0, words in ((0.50, r"flipper"), (3.16, r"flipper * species")):
        def at(f, m, x0=x0):
            return x0 + (f - 170) / 65 * wide, y0 + (m - 2500) / 4000 * tall
        c.segment((x0, y0), (x0 + wide, y0), color="ink", width=0.9)
        c.segment((x0, y0), (x0, y0 + tall), color="ink", width=0.9)
        for f in (180, 200, 220):
            u = at(f, 2500)[0]
            c.segment((u, y0), (u, y0 - 0.05), color="ink", width=0.8)
            say(c, u, y0 - 0.15, str(f))
        for m in (3000, 4000, 5000, 6000):
            v = at(170, m)[1]
            c.segment((x0, v), (x0 - 0.05, v), color="ink", width=0.8)
            say(c, x0 - 0.06, v, f"{m:,}", pos="left")
        for kind, f, m in birds():
            mark(c, *at(f, m), kind, 0.026, width=0.35)
        code(c, x0 + wide / 2, 3.16, r"mass \textasciitilde\ " + words)
        for k in (("all",) if words == "flipper" else KINDS):
            s, a, p, q = L[k]
            ends = at(p, a + s * p), at(q, a + s * q)
            c.segment(*ends, color="white", width=4.2)
            c.segment(*ends, color="ink" if k == "all" else HUE[k], width=2.2)
        say(c, x0 + wide / 2, 0.40, "flipper length, mm")
        if words == "flipper":
            say(c, x0 + 0.06, y0 + tall - 0.10, "49.7 g for 1 mm", pos="right")
        else:
            for i, kind in enumerate(KINDS):
                mark(c, x0 + 0.13, y0 + tall - 0.10 - 0.19 * i, kind, 0.055, width=0.9)
                say(c, x0 + 0.22, y0 + tall - 0.10 - 0.19 * i, f"{L[kind][0]:.1f}", pos="right")
    say(c, 0.02, 2.98, "g", pos="right")
    say(c, W / 2, 0.13, "Adelie: circle, Chinstrap: square, Gentoo: triangle")
