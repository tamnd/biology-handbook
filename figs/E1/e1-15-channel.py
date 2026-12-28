"""E1, Chapter 15, fig:e1-15-channel (01-newts-and-garter-snakes.md). The amount of tetrodotoxin that blocks half of the
channels, for three forms of the sodium channel of the garter snake (ref hague2018), and the idea in a sketch."""

import numpy as np

from _e1_15 import CODE, lines, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 2
BLOCK = (("ancestral channel", 50, "50"), ("one change", 65, "65"), ("four changes", 13000, "13,000"))


def channel(c, x, fits):
    """A channel from the side in its membrane, outside on top. The poison plugs it, or stays outside."""
    for a, b in ((x - 0.56, x - 0.3), (x + 0.3, x + 0.56)):
        c.polygon([(a, 0.72), (b, 0.72), (b, 1.12), (a, 1.12)], fill=tint("membrane", 0.75), color=None)
        for y in (0.72, 1.12):
            c.segment((a, y), (b, y), color="membrane", width=1.4)
    mouth = 0.15 if fits else 0.075
    for m in (1, -1):
        side = [(0.3, 0.6), (0.33, 0.95), (0.3, 1.3), (0.2, 1.36), (mouth, 1.3), (mouth - 0.01 if fits else 0.1, 1.12), (0.045, 1.0),
                (0.045, 0.75), (0.13, 0.62), (0.2, 0.56)]
        c.spline([(x + m * p, q) for p, q in side], closed=True, fill=tint("protein", 0.6), color="ink", width=0.8)
    t = np.radians(np.arange(6) * 60)
    y = 1.21 if fits else 1.72
    px = x if fits else x + 0.36
    c.polygon([(px + 0.12 * np.cos(k), y + 0.12 * np.sin(k)) for k in t], fill="accent", color="ink", width=0.7)
    if not fits:
        c.path([(x, 1.75), (x, 0.32)], color="ink", width=1.2, arrow="->")


@figure("e1-15-channel", size=(w(1), 2.55), panels=PANELS, cols=2,
        alt="Panel a: bars on a scale of steps of ten. Ancestral channel 50, one change 65, four changes 13,000 nanomoles in a"
            " litre. Panel b: in one channel the poison plugs the mouth of the pore; in the other it stays outside and"
            " sodium passes.")
def channel_plate(a, b):
    a.view(0, 2.55, 0, 2.1)
    x0, k = 0.12, 0.52                                         # one step of ten is k wide, and the axis begins at 1
    for d in range(5):
        a.segment((x0 + k * d, 0.42), (x0 + k * d, 0.47), color="ink", width=0.7)
        a.text((x0 + k * d, 0.42), ("1", "10", "100", "1,000", "10,000")[d], pos="below", size="footnotesize", tick=True)
    a.segment((x0, 0.42), (x0 + 4.45 * k, 0.42), color="ink", width=0.7)
    for i, (name, v, show) in enumerate(BLOCK):
        y = 1.68 - 0.54 * i
        x = x0 + k * np.log10(v)
        a.polygon([(x0, y - 0.1), (x, y - 0.1), (x, y + 0.1), (x0, y + 0.1)], fill="accent" if v > 1000 else tint("accent", 0.6),
                  color="ink", width=0.7)
        a.text((x0, y + 0.22), "\\strut " + name, pos="right", gap=1)
        a.text((x, y), show, pos="right" if v < 1000 else "left", color="ink" if v < 1000 else "white")
    a.text((1.25, 0.1), "nanomoles in a litre")
    a.caption = "poison that blocks half"
    b.view(0, 2.55, 0, 2.1)
    channel(b, 0.62, True)
    channel(b, 1.92, False)
    lines(b, 0.62, 1.92, ["poison in", "the mouth"])
    b.text((1.83, 1.92), "sodium", pos="left")
    b.text((0.62, 0.14), "\\strut ancestral")
    b.text((1.92, 0.14), "\\strut changed")
    b.caption = "the idea"
