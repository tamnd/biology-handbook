"""F7, Chapter 6, fig:f7-06-charge-curves. The net charge of three proteins at each pH, computed from their sequences (UniProt P02769, P42212, P00004) with the typical pKa values of Volume M1, Chapter 2."""

import numpy as np
from _f7_06 import CODE, GREEN, RED, Plot, inch, say, tint  # noqa: F401
from bhb.figlib import figure

W, H = 5.29, 3.3
PKA = {"N": 8.0, "C": 3.7, "D": 3.7, "E": 4.3, "H": 6.5, "c": 8.6, "Y": 9.8, "K": 10.4, "R": 13.8}
# counts: lysine, arginine, histidine, aspartate, glutamate, free cysteine, tyrosine, free amino ends
ALBUMIN = dict(K=59, R=23, H=17, D=40, E=59, c=1, Y=20, N=1)
GFP = dict(K=20, R=6, H=10, D=18, E=16, c=2, Y=11, N=1)
CYTC = dict(K=19, R=2, H=3, D=3, E=9, c=0, Y=4, N=0)


def charge(n, ph):
    q = -1 / (1 + 10 ** (PKA["C"] - ph))
    for a in ("K", "R", "H", "N"):
        q += n[a] / (1 + 10 ** (ph - PKA[a]))
    for a in ("D", "E", "c", "Y"):
        q -= n[a] / (1 + 10 ** (PKA[a] - ph))
    return q


@figure(
    "f7-06-charge-curves",
    size=(W, H),
    alt=(
        "Net charge from plus 30 to minus 40 against pH from 4 to 11, for three proteins. All three curves fall. Albumin crosses zero near pH 5.7 and is near minus 18 at pH 8. "
        "Green fluorescent protein crosses zero near pH 6.0 and is near minus 9 at pH 8. Cytochrome c is near plus 8 at pH 8 and crosses zero near pH 10. A dashed vertical line marks pH 8."
    ))
def curves(c):
    inch(c, W, H)
    f = Plot(c, (0.55, 0.5, 4.1, 2.85), (4, 11), (-40, 30))
    f.axes([4, 5, 6, 7, 8, 9, 10, 11], [-40, -30, -20, -10, 0, 10, 20, 30], "pH", "net charge", ynames=["$-40$", "$-30$", "$-20$", "$-10$", "0", "10", "20", "30"], drop=0.36)
    c.path([f(4, 0), f(11, 0)], color="muted", width=0.8)
    c.path([f(8, -40), f(8, 30)], color="mutedtext", width=0.8, dash="dashed")
    for n, col, dash in ((ALBUMIN, "ink", "solid"), (GFP, GREEN, "dashed"), (CYTC, RED, "dash dot")):
        a, b = 4.0, 11.0
        xs = np.linspace(a, b, 400)
        ys = np.array([charge(n, x) for x in xs])
        ok = (ys < 30) & (ys > -40)
        c.path([f(x, y) for x, y in zip(xs[ok], ys[ok], strict=True)], color=col, width=1.7, dash=dash)
        c.point(f(8, charge(n, 8.0)), color=col, r=2.6)
        zero = xs[np.argmin(np.abs(ys))]
        c.point(f(zero, 0), color=col, hollow=True, r=2.4)
    say(c, *f(9.35, -34), "albumin", pos="left")
    say(c, 4.18, f(11, charge(GFP, 11.0))[1], "GFP", pos="right", color=GREEN)
    say(c, 4.18, f(11, charge(CYTC, 11.0))[1], "cytochrome c", pos="right", color=RED)
