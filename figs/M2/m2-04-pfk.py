"""M2, Chapter 4, fig:m2-04-pfk. Three human phosphofructokinases: what the signals do, and the rate against fructose
6-phosphate. Fernandes and co-workers 2020."""

import math

import numpy as np
from _m2_04 import MARK, inch, lines
from bhb.figlib import figure

FORMS = ("muscle", "liver", "platelet")
COLORS = ("series1", "series2", "series3")
SIGNALS = (("AMP", (0.75, 8.66, 2.62)), ("fructose|2,6-bisphosphate", (1.82, 2.48, 2.11)), ("citrate", (0.64, 1.02, 0.22)),
           ("twice the|ATP", (0.78, 0.69, 0.50)))
CURVES = ((0.147, 1.82), (1.360, 3.10), (1.333, 2.18))       # half speed in mmol per litre, Hill coefficient


def mark(c, p, k, r=0.052):
    """The sign of a form: disc, square, triangle."""
    x, y = p
    kw = {"fill": COLORS[k], "color": "white", "width": 0.6, "layer": MARK}
    if k == 0:
        c.circle(p, r, **kw)
    elif k == 1:
        c.path([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], closed=True, **kw)
    else:
        c.path([(x - 1.15 * r, y - 0.8 * r), (x + 1.15 * r, y - 0.8 * r), (x, y + 1.2 * r)], closed=True, **kw)


@figure("m2-04-pfk", size=(5.29, 2.75), panels=2, ratios=(1.2, 1), alt="Left, a chart of the factors by which four"
        " signals change the rate of three forms of the enzyme, on an axis from 0.2 to 10. Right, three curves of rate"
        " against fructose 6-phosphate.")
def draw(a, b):
    inch(a)
    x0, u, h = 0.92, 1.72, 1.85
    at = lambda v: x0 + u * (math.log10(v) + 0.75) / 1.75
    a.path([(x0, 0), (x0 + u, 0)], color="ink", width=0.8)
    for v in (0.2, 0.5, 1, 2, 5, 10):
        a.path([(at(v), 0), (at(v), -0.05)], color="ink", width=0.8)
        a.text((at(v), -0.06), f"{v:g}", pos="below", gap=0)
    a.path([(at(1), 0), (at(1), h)], color="ink", width=0.8, dash="dashed")
    a.text((at(1) - 0.08, h), "slower", pos="left", size="small", gap=0)
    a.text((at(1) + 0.08, h), "faster", pos="right", size="small", gap=0)
    a.text((x0 + u / 2, -0.23), "times the rate", pos="below", size="small", gap=0)
    for i, (name, values) in enumerate(SIGNALS):
        y = 1.52 - 0.42 * i
        lines(a, (0, y), name, pos="right", align="left", gap=0)
        for k, v in enumerate(values):
            yk = y + 0.105 * (1 - k)
            a.path([(at(1), yk), (at(v), yk)], color=COLORS[k], width=1.3)
            mark(a, (at(v), yk), k)
    inch(b)
    w, h = 1.95, 1.75
    b.path([(0, h), (0, 0), (w, 0)], color="ink", width=0.8)
    for v in range(5):
        b.path([(v * w / 4, 0), (v * w / 4, -0.05)], color="ink", width=0.8)
        b.text((v * w / 4, -0.06), str(v), pos="below", gap=0)
    for v, word in ((0, "0"), (0.5, "0.5"), (1, "1")):
        b.path([(0, v * h), (-0.05, v * h)], color="ink", width=0.8)
        b.text((-0.07, v * h), word, pos="left", gap=0)
    b.path([(0, h / 2), (w, h / 2)], color="muted", width=0.6, dash="dotted")
    x = np.linspace(0, 4, 161)
    for k, (half, n) in enumerate(CURVES):
        y = x**n / (half**n + x**n)
        b.path([(p * w / 4, q * h) for p, q in zip(x, y, strict=True)], color=COLORS[k], width=1.6)
        v = (0.75, 2.5, 3.2)[k]
        mark(b, (v * w / 4, v**n / (half**n + v**n) * h), k)
        mark(b, (1.12, 0.52 - 0.19 * k), k)
        b.text((1.21, 0.52 - 0.19 * k), FORMS[k], pos="right", gap=0)
    b.text((-0.2, h + 0.06), "share of the top rate", pos="above right", size="small", gap=0)
    b.text((w / 2, -0.23), "fructose 6-phosphate, mmol/L", pos="below", size="small", gap=0)
