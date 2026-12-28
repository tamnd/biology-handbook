"""C1, Chapter 2, fig:thiomargarita. The giant sulfur bacterium of Guadeloupe, whole and in cross section
(volland2022). The width of the thread is not confirmed, so the cut has no scale bar."""

import numpy as np

from bhb.figlib import WIDE, figure, tint
from bhb.figlib import bio

from _c1_02 import CODE, DNA, LIVING, MEMBRANE, STORE  # noqa: F401

THREAD = 9.72       # length of the thread, millimetres (volland2022)


def whole(c):
    """The white thread standing on a brown leaf, with buds at its tip. Left panel, scale in millimetres."""
    c.spline([(-7, -0.6), (-3, 0.2), (2, 0.4), (7, -0.1), (8, -0.9), (3, -1.4), (-3, -1.5), (-7, -1.2)],
             color="ink", width=0.8, closed=True, fill=tint(MEMBRANE, 0.4))       # the mangrove leaf
    w = 0.35
    for dy, r in ((1.0, 0.33), (0.35, 0.36)):                                     # buds in a row at the tip
        c.circle((0, THREAD + dy - 0.3), r, color="ink", width=0.8, fill="white")
    c.spline([(-w, 0), (-w, THREAD - 0.6), (0, THREAD - 0.2), (w, THREAD - 0.6), (w, 0)],
             color="ink", width=0.9, closed=True, fill="white")                   # the thread
    c.path([(-0.25, THREAD + 0.6), (-1.6, THREAD + 0.6)], color="muted", width=0.5)
    c.text((-1.6, THREAD + 0.6), "buds", pos="left", gap=1.5)
    c.path([(6.2, -1.0), (6.2, -2.2)], color="muted", width=0.5)
    c.text((6.2, -2.2), "leaf", pos="below", gap=1.5)
    bio.scale_bar(c, (-7, -2.6), 2, text="2 mm")


def cut(c):
    """A cross section: a wide pale vacuole and a thin outer layer with sacs of DNA. Right panel, not to scale."""
    R = 10.0
    c.circle((0, 0), R, fill=tint(LIVING, 0.6), color="ink", width=1.0)           # the outer living layer
    c.circle((0, 0), 0.8 * R, fill=tint(STORE, 0.86), color="muted", width=0.6)   # the wide vacuole
    for i in range(26):
        a = (i + 0.5) * 2 * np.pi / 26 - np.pi / 2
        p = (0.9 * R * np.cos(a), 0.9 * R * np.sin(a))
        c.circle(p, 0.55, color="ink", width=0.5, fill=tint(DNA, 0.4) if i % 3 == 1 else "white")
    a = 1.5 * 2 * np.pi / 26 - np.pi / 2                                          # a marked sac
    p = np.array([0.9 * R * np.cos(a), 0.9 * R * np.sin(a)])
    c.path([p, (5.4, -11.6)], color="ink", width=0.5)
    c.text((5.4, -11.6), "DNA sac", pos="below", gap=1.5)
    c.text((0, 0), "vacuole", pos="center")
    c.arrow((0, -0.8 * R), (0, -R), color="accent", width=0.9, both=True)
    c.path([(0, -R), (-3.6, -11.6)], color="accent", width=0.5)
    c.label((-3.6, -11.6), r"3\,\mu\mathrm{m}", pos="below", color="accent", gap=1.5)
    bio.not_to_scale(c, (0, -13.6))


@figure("c1-02-thiomargarita", size=(4.6, 2.7), panels=2,
        alt="On the left a white thread stands on a brown leaf, with a bar of 2 millimetres, and buds at its "
            "tip. On the right a cut across it shows a wide pale vacuole and a thin outer layer with small dots, "
            "some marked as sacs with DNA. The layer is marked 3 micrometres.")
def thiomargarita(a, b):
    assert round(THREAD, 1) == 9.7
    a.view(-8, 9, -4.4, 11.8)
    b.view(-13, 13, -15.8, 11.2)
    whole(a)
    cut(b)
