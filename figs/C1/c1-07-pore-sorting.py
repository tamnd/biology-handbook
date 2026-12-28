"""C1, Chapter 7, fig:pore-sorting (02-the-envelope-and-its-gates.md). What a nuclear pore lets through. A small ball
slips straight through; a medium ball of about 40 kDa passes more slowly; a large ball with no tag is turned back; the
same large ball with a small address tag is walked through by a carrier protein. Free passage falls off above about 40
to 60 kDa (mmegias). A schematic of our own, not to scale."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from _c1_07 import CARRIER, SKIN, bag, sieve


CODE = "C1"


def pore(c):
    """One pore in the double envelope: cytoplasm above, nucleus below, a filled channel between."""
    for y in (0.35, -0.35):
        c.segment((-2.0, y), (-0.55, y), color=SKIN, width=2.6)
        c.segment((0.55, y), (2.0, y), color=SKIN, width=2.6)
    for sx in (-0.55, 0.55):
        c.segment((sx, 0.45), (sx, -0.45), color=SKIN, width=2.2)
    for t in np.linspace(-0.35, 0.35, 4):      # the sieve in the channel
        c.segment((t, -0.35), (t + 0.2, 0.35), color="muted", width=0.5)


@figure("c1-07-pore-sorting", size=(4.28, 2.25), alt="The same pore, drawn four times, with things approaching from the cytoplasm. A small ball, water or"
            " an ion, slips straight through. A medium ball marked 40 kilodaltons also passes, more slowly. A"
            " large ball with no tag is turned back. The same large ball, now carrying a small tag marked address,"
            " is let through by a carrier.")
def pore_sorting(c):
    inches(c, 4.28, 2.25)
    y0, y1, w = 0.72, 0.94, 0.17
    xs = (0.86, 1.72, 2.42, 3.68)
    edges = [(0.0, xs[0] - w)] + [(a + w, b - w) for a, b in zip(xs, xs[1:])] + [(xs[-1] + w, 4.16)]
    for a, b in edges:
        bag(c, a, b, y0, y1, width=1.6)
    for k, x in enumerate(xs):
        sieve(c, x - 0.15, x + 0.15, y0, y1, seed=k, n=6)
    kw = dict(color="ink", width=1.1)
    # 1: a small ball, water or an ion, slips straight through.
    c.circle((xs[0], 1.36), 0.045, fill=tint("water", 0.4), color="water", width=0.9)
    c.arrow((xs[0], 1.28), (xs[0], 0.4), **kw)
    # 2: a ball of about 40 kDa goes through more slowly.
    c.circle((xs[1], 1.4), 0.085, fill=tint("water", 0.6), color="water", width=0.9)
    c.path([(xs[1], 1.28), (xs[1], 0.4)], arrow="->", dash="dashed", **kw)
    # 3: a large ball with no address is turned back.
    c.circle((xs[2], 1.4), 0.15, fill=tint("ink", 0.75), color="ink", width=0.9)
    c.path(shape.spline(np.array([(xs[2], 1.2), (xs[2] + 0.02, 1.07), (xs[2] + 0.12, 1.02), (xs[2] + 0.23, 1.08),
                                  (xs[2] + 0.27, 1.3)])), arrow="->", **kw)
    # 4: the same ball with an address, held by a carrier.
    x = xs[3]
    c.circle((x, 1.4), 0.15, fill=tint("ink", 0.75), color="ink", width=0.9)
    c.rounded_rect(x + 0.13, 1.34, x + 0.3, 1.46, 0.03, fill=CARRIER, color=CARRIER, width=0.8)
    t = np.radians(np.linspace(110, 250, 20))
    c.polyline(np.stack([x + 0.2 * np.cos(t), 1.4 + 0.2 * np.sin(t)], axis=1), color="energy", width=3.0)
    c.arrow((x, 1.19), (x, 0.4), **kw)
    c.segment((x + 0.22, 1.32), (x + 0.3, 1.2), color="muted", width=0.5)
    c.text((x + 0.2, 1.12), "address", pos="right", gap=0, color=CARRIER)
    lines(c, (x - 0.24, 1.4), "carrier", pos="left", align="right", gap=0, color="energy")
    for x, words in zip(xs, (r"water, ions:\\slip through", r"40 kDa:\\slower", r"large:\\turned back", r"large, with\\an address:\\carried in")):
        lines(c, (x, 1.87), words)
    c.text((0.0, 1.14), "cytoplasm", pos="right", gap=0, color="muted")
    c.text((0.0, 0.5), "nucleus", pos="right", gap=0, color="muted")
