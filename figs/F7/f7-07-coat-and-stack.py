"""F7, Chapter 7, fig:f7-07-coat-and-stack. A coat for each chain, a thin stack, and the net that sorts."""

import numpy as np
from _f7_07 import CODE, PALE, SHADE, blob, card, coated, inch, lines, minus, say  # noqa: F401
from bhb.figlib import BACK, figure, tint

PANELS = 3
SORT = [("series1", 1.05), ("series3", 0.62), ("series4", 0.32)]


@figure(
    "f7-07-coat-and-stack",
    size=(5.32, 3.15),
    alt=(
        "Three panels. Panel a: three folded proteins of different size and shape, an arrow, and below it three straight chains of "
        "different length with a coat of small charged heads. Panel b: in the upper gel chloride "
        "runs ahead, glycine follows, and the three chains lie as thin lines between them. Panel c: in the lower gel, "
        "with a net of dots, glycine has passed the chains, and the chains stand apart, the shortest one lowest."
    ))
def coat(c):
    inch(c)
    top, low, w = 1.35, -1.35, 1.72
    xs = [k * (w + 0.06) for k in range(3)]
    for k, x in enumerate(xs):
        card(c, x - w / 2, low, x + w / 2, top)
        say(c, x, low - 0.15, f"({'abc'[k]})")
    # (a)
    for (color, _), x, r, seed in zip(SORT, (-0.46, 0.08, 0.52), (0.25, 0.19, 0.13), (4, 9, 2), strict=True):
        blob(c, x, 0.97, r, tint(color, 0.45), color, seed)
    c.arrow((-0.55, 0.62), (-0.55, 0.22), color="ink", width=1.4)
    lines(c, (-0.43, 0.42), "heat and|SDS", pos="right", align="left", gap=0)
    for (color, long), y in zip(SORT, (-0.05, -0.5, -0.95), strict=True):
        coated(c, -0.52, y, long, 2.0, color, 0.105)
    # (b)
    x = xs[1]
    c.polygon([(x - w / 2 + 0.03, 0.98), (x + w / 2 - 0.03, 0.98), (x + w / 2 - 0.03, 0.12), (x - w / 2 + 0.03, 0.12)], fill=tint("series2", 0.86), color=None, layer=BACK)
    c.polygon([(x - w / 2 + 0.03, -0.12), (x + w / 2 - 0.03, -0.12), (x + w / 2 - 0.03, low + 0.07), (x - w / 2 + 0.03, low + 0.07)], fill=PALE, color=None, layer=BACK)
    say(c, x, 0.55, "glycine")
    for (color, _), y in zip(SORT, (0.07, 0.0, -0.07), strict=True):
        c.segment((x - 0.6, y), (x + 0.6, y), color=color, width=3.0)
    say(c, x, -0.62, "chloride")
    c.arrow((x + 0.68, 0.45), (x + 0.68, -0.45), color="ink", width=1.4)
    say(c, x, 1.16, "upper gel")
    # (c)
    x = xs[2]
    rng = np.random.default_rng(2)
    c.polygon([(x - w / 2 + 0.03, 0.98), (x + w / 2 - 0.03, 0.98), (x + w / 2 - 0.03, low + 0.07), (x - w / 2 + 0.03, low + 0.07)], fill=tint("series2", 0.86), color=None, layer=BACK)
    for i in range(11):
        for j in range(15):
            px, py = x - 0.76 + 0.152 * i + rng.normal(0, 0.02), 0.9 - 0.15 * j + rng.normal(0, 0.02)
            if abs(py + 0.96) > 0.12 or abs(px - x) > 0.36:
                c.circle((px, py), 0.018, fill=tint("muted", 0.35), color=None, layer=BACK)
    for (color, _), y in zip(SORT, (0.55, 0.05, -0.55), strict=True):
        c.segment((x - 0.6, y), (x + 0.6, y), color=color, width=3.0)
    say(c, x, -0.96, "glycine")
    say(c, x, 1.16, "lower gel")
