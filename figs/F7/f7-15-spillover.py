"""F7, Chapter 15, fig:f7-15-spillover. Two dyes, two windows, and the dots before and after the correction."""

import numpy as np
from _f7_15 import CODE, axes, card, head, inch, lines, say  # noqa: F401
from bhb.figlib import figure, tint

NM = np.linspace(480, 680, 401)
GREEN = np.where(NM < 522, np.exp(-(((NM - 522) / 14) ** 2)), np.exp(-(((NM - 522) / 43) ** 2)))
YELLOW = np.where(NM < 578, np.exp(-(((NM - 578) / 27) ** 2)), np.exp(-(((NM - 578) / 34) ** 2)))
EDGE = 555
SPILL = np.array([[0.80, 0.10], [0.20, 0.90]])
_g, _y = (float(d[NM < EDGE].sum() / d.sum()) for d in (GREEN, YELLOW))
assert abs(_g - 0.80) < 0.02 and abs(_y - 0.10) < 0.02, (_g, _y)

rng = np.random.default_rng(6)
DYES = np.array([[0, 0], [1000, 0], [0, 1000], [1000, 1000]])
TRUE = np.repeat(DYES, 45, axis=0) * np.exp(rng.normal(0, 0.09, (180, 1)))
READ = TRUE @ SPILL.T + rng.normal(0, 1, (180, 2)) * (np.sqrt(TRUE @ SPILL.T) + 14)
FIXED = np.linalg.solve(SPILL, READ.T).T
assert np.allclose(np.linalg.solve(SPILL, [850, 650]), [1000, 500])


@figure(
    "f7-15-spillover",
    size=(5.33, 3.2),
    alt=(
        "On top two curves over the colour of light: a green dye and a yellow dye. A line parts the green window from the yellow window. "
        "Of the green dye 80 of 100 units fall into the green window and 20 into the yellow one; of the yellow dye 10 and 90. Below "
        "two plots of dots with four groups. Before the correction the groups lean towards each other, after it they stand at the "
        "corners of a square."
    ))
def spill(c):
    inch(c)
    a = axes(c, 0.35, 2.1, 4.75, 0.85, (480, 680), (0, 1.08), xt=(500, 550, 600, 650))
    for d, color in ((GREEN, "plastid"), (YELLOW, "rna")):
        c.path([a(u, v) for u, v in zip(NM[::4], d[::4], strict=True)], color=color, width=1.5)
        left = NM < EDGE if color == "rna" else NM >= EDGE
        us, vs = NM[left][::4], d[left][::4]
        c.path([a(us[0], 0), *[a(u, v) for u, v in zip(us, vs, strict=True)], a(us[-1], 0)], closed=True, fill=tint(color, 0.55), color=None, width=0, layer=0)
    c.segment(a(EDGE, 0), a(EDGE, 1.28), color="ink", width=1.1, dash="dashed")
    say(c, a(505, 0)[0], a(0, 1.22)[1], "green window")
    say(c, a(620, 0)[0], a(0, 1.22)[1], "yellow window")
    say(c, a(497, 0)[0], a(0, 0.72)[1], "80", color="plastid")
    say(c, a(566, 0)[0] + 0.05, a(0, 0.1)[1], "20", color="plastid")
    say(c, a(549, 0)[0], a(0, 0.1)[1], "10", color="rna")
    say(c, a(622, 0)[0], a(0, 0.72)[1], "90", color="rna")
    say(c, 5.02, 1.98, "nm")
    for x, data, words in ((0.95, READ, "as read"), (3.4, FIXED, "corrected")):
        b = axes(c, x, 0.3, 1.35, 1.35, (-250, 1500), (-250, 1500))
        c.stipple([b(*p) for p in data], 0.03, color="muted")
        c.segment(b(0, -250), b(0, 1500), color="light", width=0.7)
        c.segment(b(-250, 0), b(1500, 0), color="light", width=0.7)
        lines(c, (x - 0.55, 1.42), words, pos="center")
        say(c, x + 0.68, 0.17, "green window")
        c.text((x - 0.12, 0.92), r"\rotatebox{90}{\strut yellow}", box=(0.45, 1.6))
