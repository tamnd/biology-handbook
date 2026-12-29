"""F6, Chapter 4, fig:f6-04-across-scales (07-functions-across-scales.md). Three cells at one true scale, and the surface
of a ball for each piece of its volume over six powers of ten: the function of c04balls."""

import math

from _f6_04 import ball, egg, lead, say, w, yeast
from bhb.figlib import figure

W, H = w(1), 3.05
BALLS = [("ribosome", 0.025, "240"), ("bacterium", 1.0, "6"), ("yeast", 5.0, "1.2"), ("human egg", 120.0, "0.05"), ("frog egg", 1250.0, "0.0048")]
X0, Y0, D = 0.50, 0.48, 0.325                  # the corner of the plot, and one power of ten in inches
for _, d, r in BALLS:
    s, v = math.pi * d * d, math.pi / 6 * d ** 3
    assert float(f"{s / v:.2g}") == float(r)


def at(d, r):
    return X0 + D * (math.log10(d) + 2), Y0 + D * (math.log10(r) + 3)


@figure("f6-04-across-scales", size=(W, H), aspect="equal", panels=2, cols=2,
        alt="Panel a shows three cells at one scale. A human egg fills the panel, a yeast cell is a small dot beside it, and a bacterium is a speck. Panel b is a graph with powers of ten on both axes. Across is the width from 0.01 to 10000 "
            "micrometres, up is the surface for each cubic micrometre from 0.001 to 1000. Five points lie on one straight line that falls: ribosome 240, bacterium 6, yeast 1.2, human egg 0.05 and frog egg 0.0048.")
def scales(a, b):
    for c in (a, b):
        c.view(0, 2.56, 0, 2.55)
    u = 1.68 / 120                              # inches for one micrometre
    egg(a, 0.94, 1.44, 60 * u, coat=False)
    say(a, 0.94, 0.42, "human egg")
    yeast(a, 2.16, 1.72, 2.5 * u, k=0.6)
    say(a, 2.16, 1.93, "yeast")
    a.circle((2.16, 1.06), 0.5 * u, n=16, fill="ink", color=None)
    say(a, 2.16, 0.86, "bacterium")
    a.segment((1.86, 0.40), (1.86 + 20 * u, 0.40), width=2.2)
    say(a, 1.86 + 10 * u, 0.23, r"$20\,\mu\text{m}$")
    # the plot
    top, end = Y0 + 6 * D, X0 + 6 * D
    for i in range(0, 7, 2):
        b.segment((X0 + i * D, Y0), (X0 + i * D, top), color="light", width=0.6)
        b.segment((X0, Y0 + i * D), (end, Y0 + i * D), color="light", width=0.6)
        say(b, X0 + i * D, Y0 - 0.13, f"$10^{{{i - 2}}}$")
    for i in range(0, 7):
        b.segment((X0 + i * D, Y0), (X0 + i * D, Y0 + 0.04), width=0.7)
        b.segment((X0, Y0 + i * D), (X0 + 0.04, Y0 + i * D), width=0.7)
    for i in (1, 3, 5):
        say(b, X0 - 0.06, Y0 + i * D, f"$10^{{{i - 3}}}$", pos="left")
    b.path([(X0, top), (X0, Y0), (end, Y0)], width=1.0)
    say(b, X0 + 3 * D, 0.12, r"width, $\mu\text{m}$")
    say(b, 0.08, top + 0.13, r"$\mu\text{m}^2$ for each $\mu\text{m}^3$", pos="right")
    b.segment(at(0.01, 600), at(6000, 0.001), color="accent", width=1.3)
    for name, d, r in BALLS:
        p = at(d, 6 / d)
        b.point(p, r=2.4, color="accent")
        say(b, p[0] + 0.06, p[1] + 0.10, name, pos="right")
    a.caption, b.caption = "one scale", "one line"
