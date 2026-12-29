"""F6, Chapter 15, fig:f6-15-two-sides (03-what-the-tilde-means.md). Which gaps are made small on each side of the tilde."""

import numpy as np

from _f6_15 import birds, code, fit, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.05
B = [b[1:] for b in birds()]
K, S = fit(B)
KB, SB = fit([(m, f) for f, m in B])
assert round(K, 2) == 49.69 and round(KB, 5) == 0.01528
NEAR = [(181, 3250), (191, 3100), (195, 4650), (202, 3400), (208, 5250), (215, 4650), (222, 5800), (228, 5200)]
PICK = [min(B, key=lambda q: abs(q[0] - f) / 65 + abs(q[1] - m) / 4000) for f, m in NEAR]  # eight real birds
assert len(set(PICK)) == 8


@figure("f6-15-two-sides", size=(W, H), aspect="equal",
        alt="Two plots with the same pale cloud of 342 penguins, flipper length to the right and body mass upwards, and the "
            "same eight dark points. In the left plot, mass tilde flipper, a line rises through the cloud and each dark "
            "point is joined to it by a vertical stroke. In the right plot, flipper tilde mass, the line is steeper and the "
            "strokes are horizontal.")
def two_sides(c):
    c.view(0, W, 0, H)
    for x0, words, sideways in ((0.34, r"mass \textasciitilde\ flipper", False), (3.02, r"flipper \textasciitilde\ mass", True)):
        y0, wide, tall = 0.46, 2.16, 2.14

        def at(f, m, x0=x0, y0=y0, wide=wide, tall=tall):
            return x0 + (f - 170) / 65 * wide, y0 + (m - 2500) / 4000 * tall
        for f, m in B:
            c.circle(at(f, m), 0.017, n=10, fill=tint("ink", 0.80), color=None)
        c.arrow((x0, y0), (x0 + wide + 0.08, y0), width=1.0)
        c.arrow((x0, y0), (x0, y0 + tall + 0.06), width=1.0)
        if sideways:
            ends = [(SB + KB * m, m) for m in (2650, 6400)]
        else:
            ends = [(f, S + K * f) for f in (172, 233)]
        c.path(np.array([at(*e) for e in ends]), color="accent", width=2.0)
        for f, m in PICK:
            q = (SB + KB * m, m) if sideways else (f, S + K * f)
            c.segment(at(f, m), at(*q), color="ink", width=1.3)
            c.circle(at(f, m), 0.042, n=20, fill="ink", color="white", width=0.4)
        code(c, x0 + wide / 2, 2.88, words)
        say(c, x0 + wide / 2, 0.24, "flipper length")
        say(c, x0 - 0.17, y0 + tall / 2, "body mass", turn=True)
