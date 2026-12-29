"""B1, Chapter 7, fig:b1-07-dilution-strip (section 2). The four steps of a serial dilution, one panel for each."""

import numpy as np

from _b1_07 import FAINT, dish, say, scatter, tube, w
from bhb.figlib import figure, tint

W, H = w(1), 3.55
PW, PH = 2.60, 1.46
SHADES = (tint("accent", 0.45), tint("accent", 0.74), tint("accent", 0.92))
XS = (0.45, 1.30, 2.15)
NAMES = (r"$10^{-1}$", r"$10^{-2}$", r"$10^{-3}$")


def cup(c, x, y):
    c.polygon([(x - 0.30, y + 0.24), (x - 0.24, y - 0.30), (x + 0.24, y - 0.30), (x + 0.30, y + 0.24)], fill="accent", color=None)
    c.path([(x - 0.33, y + 0.40), (x - 0.24, y - 0.31), (x + 0.24, y - 0.31), (x + 0.33, y + 0.40)], color="ink", width=1.3)
    c.spline([(x + 0.31, y + 0.24), (x + 0.50, y + 0.20), (x + 0.48, y - 0.06), (x + 0.28, y - 0.10)], color="ink", width=1.3)
PANELS = 4


@figure("b1-07-dilution-strip", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Four panels. Panel a: a cup and a first tube, with an arrow marked 1 millilitre into 9 millilitres. Panel b: three tubes in a row marked one "
            "tenth, one hundredth and one thousandth, each paler than the one before, with arrows between them. Panel c: from each tube an arrow marked 0.1 "
            "millilitres goes down to an empty round plate. Panel d: the three plates after some days: 40 colonies on the first, 4 on the second and none "
            "on the third.")
def dilution_strip(a, b, d, e):
    for c in (a, b, d, e):
        c.view(0, PW, 0, PH)
    cup(a, 0.52, 0.72)
    tube(a, 2.12, 0.76, 0.30, 1.16, fill=SHADES[0])
    a.arrow((1.10, 0.92), (1.88, 0.92), color="ink", width=1.6)
    say(a, 1.49, 1.24, "1 mL")
    say(a, 1.49, 1.07, "into 9 mL")
    say(a, 2.12, 0.08, NAMES[0])
    a.caption = "one tenth"
    for x, f, n in zip(XS, SHADES, NAMES, strict=True):
        tube(b, x, 0.76, 0.30, 1.16, fill=f)
        say(b, x, 0.08, n)
    for x in XS[:2]:
        b.arrow((x + 0.22, 0.92), (x + 0.63, 0.92), color="ink", width=1.6)
        say(b, x + 0.425, 1.07, "1 mL")
    b.caption = "again, and again"
    for x, f in zip(XS, SHADES, strict=True):
        tube(d, x, 1.16, 0.22, 0.58, fill=f)
        d.arrow((x, 0.84), (x, 0.66), color="ink", width=1.4)
        say(d, x + 0.06, 0.76, "0.1 mL", pos="right")
        dish(d, x, 0.32, 0.30, fill=FAINT)
    d.caption = "a little on a plate each"
    rng = np.random.default_rng(3)
    for x, n, name in zip(XS, (40, 4, 0), NAMES, strict=True):
        dish(e, x, 0.76, 0.40, fill=FAINT)
        for px, py in scatter(rng, n, 0.32, 0.066 if n > 9 else 0.2):
            e.circle((x + px, 0.76 + py), 0.025, fill="accent", color=None)
        say(e, x, 1.30, name)
        say(e, x, 0.20, str(n))
    e.caption = "some days later"
