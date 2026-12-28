"""E1, Chapter 15, fig:e1-15-mud-layers (07-running-to-stay-in-place.md). Water fleas of one layer of mud meet parasites from
three layers, and the mean share that is infected. Data: Decaestecker and others 2007, ref decaestecker2007."""

import numpy as np

from _e1_15 import CODE, ellipse, layers, lines, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 2

SHARE = (("the past", 55), ("the present", 65), ("the future", 57))


def flea(c, x, y, s):
    """A water flea from the side, s high."""
    c.spline([(x - 0.3 * s, y + 0.3 * s), (x - 0.1 * s, y + 0.47 * s), (x + 0.14 * s, y + 0.4 * s), (x + 0.32 * s, y + 0.08 * s),
              (x + 0.24 * s, y - 0.28 * s), (x + 0.02 * s, y - 0.44 * s), (x - 0.16 * s, y - 0.25 * s), (x - 0.12 * s, y + 0.06 * s)],
             closed=True, fill="white", color="ink", width=0.8)
    c.path([(x + 0.04 * s, y - 0.42 * s), (x + 0.12 * s, y - 0.66 * s)], color="ink", width=0.8)
    c.circle((x - 0.1 * s, y + 0.29 * s), 0.05 * s, color=None, fill="ink", n=12)
    for q in ((-0.38, 0.52), (-0.5, 0.36), (-0.5, 0.2)):
        c.path([(x - 0.06 * s, y + 0.16 * s), (x + q[0] * s, y + q[1] * s)], color="ink", width=0.7)
    for p in np.array(ellipse(0.09 * s, 0.13 * s, n=4, x=x + 0.1 * s, y=y - 0.04 * s)):
        c.circle(p, 0.05 * s, color="ink", width=0.4, fill=tint("ink", 0.8), n=12)


@figure("e1-15-mud-layers", size=(w(1), 2.8), panels=PANELS, cols=2,
        alt="Panel a: fleas of the middle layer of mud meet parasites from the layer above, the future, from their own layer, the"
            " present, and from the layer below, the past. Panel b: infected fleas, 55, 65 and 57 percent.")
def mud_layers(a, b):
    a.view(0, 2.55, 0, 2.3)
    layers(a, 0.05, 0.12, 1.05, 1.92, dark=2)
    a.text((0.05, 2.13), "\\strut parasites from", pos="right", gap=0)
    a.text((1.08, 1.74), "\\strut youngest layer", color="mutedtext", pos="right")
    a.text((1.08, 0.3), "\\strut oldest layer", color="mutedtext", pos="right")
    for y, words in ((1.38, "the future"), (1.02, "the present"), (0.66, "the past")):
        a.path([(1.1, y), (1.5, 1.02 + 0.3 * (y - 1.02))], color="accent", width=1.3, arrow="->")
        a.text((0.55, y), "\\strut " + words)
    flea(a, 1.82, 1.04, 0.42)
    lines(a, 1.9, 0.68, ["fleas of the", "middle layer"])
    a.caption = "one layer of fleas"
    b.view(0, 2.55, 0, 2.3)
    x0, y0, k = 0.42, 0.5, 1.45 / 80
    for v in range(0, 81, 20):
        b.segment((x0, y0 + k * v), (2.5, y0 + k * v), color="light", width=0.5)
        b.text((x0, y0 + k * v), str(v), pos="left", size="footnotesize", tick=True)
    b.segment((x0, y0), (x0, y0 + k * 80), color="ink", width=0.7)
    for i, (words, v) in enumerate(SHARE):
        x = x0 + 0.36 + 0.68 * i
        b.polygon([(x - 0.2, y0), (x + 0.2, y0), (x + 0.2, y0 + k * v), (x - 0.2, y0 + k * v)],
                  fill="accent" if v == 65 else tint("accent", 0.6), color="ink", width=0.7)
        b.text((x, y0 + k * v), str(v), pos="above", halo=True)
        first, second = words.split(" ", 1)
        b.text((x, y0 - 0.12), "\\strut " + second)
    b.segment((x0, y0), (2.5, y0), color="ink", width=0.7)
    b.text((0.05, 2.18), "infected fleas (percent)", pos="right", gap=0)
    b.text((1.4, 0.12), "\\strut origin of the parasites")
    b.caption = "who infects most"
