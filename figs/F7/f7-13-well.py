"""F7, Chapter 13, fig:f7-13-well. A well in five steps, and the curve of known samples (made-up numbers)."""

import math

import numpy as np
from _f7_13 import CODE, YELLOW, antibody, blob, frame, head, inch, lines, well
from bhb.figlib import figure

PANELS = 5

KNOWN = ((1, 0.06), (3, 0.21), (10, 0.69), (30, 1.48), (100, 2.20), (300, 2.47))
W, H = 0.86, 0.95


def curve(x):
    return 2.6 / (1 + (23.7 / x) ** 1.176)


def upright(c, x, y, s, color="ink"):
    """A catcher: its leg stands on the plastic and its hands point up."""
    antibody(c, x, y + s, s, turn=180, color=color, width=2.0)


@figure(
    "f7-13-well",
    size=(5.29, 3.6),
    alt=(
        "(a) A well in five steps: 1 catcher, antibodies stand on the bottom. 2 cover, pale balls fill the plastic. "
        "3 X is caught. 4 a second antibody with an orange enzyme sits on X. 5 colour, the liquid is yellow. (b) Known "
        "samples from 1 to 300 nanograms per millilitre on a scale of powers of ten; the readings 0.06, 0.21, 0.69, "
        "1.48, 2.20 and 2.47 lie on an S curve. Dashed lines lead from 0.21 to 3 and from 0.63 to 9."
    ))
def wells(c):
    inch(c)
    y0 = 2.35
    head(c, 0, y0 + 0.75, "(a)", pos="right", gap=0)
    for k, words in enumerate(("catcher", "cover", "X", "enzyme", "yellow")):
        x = 0.78 + 1.0 * k
        well(c, x, y0, W, H, 0.92 if k == 4 else 0, YELLOW if k == 4 else None)
        for dx in (-0.22, 0.22):
            upright(c, x + dx, y0 + 0.02, 0.27)
            if k >= 2:
                blob(c, x + dx - 0.08, y0 + 0.34, 0.065, "series1", seed=3)
            if k >= 3:
                antibody(c, x + dx, y0 + 0.42, 0.27, enzyme=True, width=2.0)
        if k >= 1:
            for dx in (-0.36, -0.29, -0.13, -0.045, 0.045, 0.13, 0.3, 0.37):
                c.circle((x + dx, y0 + 0.045), 0.035, fill="#F4EBD3", color="muted", width=0.5)
        c.text((x, y0 - 0.15), rf"\strut\textbf{{{k + 1}}}~" + words)
    head(c, 0, 1.78, "(b)", pos="right", gap=0)
    at = frame(c, 0.78, 0, 3.0, 1.78, (-0.1, 2.6), (0, 2.7), xticks=[math.log10(v) for v in (1, 3, 10, 30, 100, 300)], yticks=(0, 1, 2),
               xform=lambda u: f"${round(10**u)}$", yform=lambda v: f"${v}$")
    u = np.linspace(-0.1, 2.6, 90)
    c.spline([at(v, curve(10**v)) for v in u], color="series1", width=1.6)
    for v, a in KNOWN:
        c.circle(at(math.log10(v), a), 0.04, fill="white", color="series1", width=1.3)
    for v, a, col in ((3, 0.21, "muted"), (9, 0.63, "series2")):
        c.polyline([at(-0.1, a), at(math.log10(v), a), at(math.log10(v), 0)], color=col, width=1.1, dash="dashed")
    lines(c, (at(0, 0)[0] + 1.5, -0.42), "X in the known samples, ng/mL")
    lines(c, (0.28, 0.92), "reading")
    lines(c, (3.95, 1.66), "ceiling:|do not read", pos="right", align="left", gap=0)
    lines(c, (3.95, 0.95), "slope: read|here", pos="right", align="left", gap=0)
    lines(c, (3.95, 0.24), "floor", pos="right", align="left", gap=0)
