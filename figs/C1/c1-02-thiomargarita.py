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
    w = 0.45
    c.spline([(-w, 0), (-w, THREAD - 0.4), (0, THREAD), (w, THREAD - 0.4), (w, 0)],
             color="ink", width=0.9, closed=True, fill="white")                   # the thread
    for dx, dy in ((-0.5, 0.3), (0.5, 0.2), (0, 0.8)):                            # buds at the tip
        c.circle((dx, THREAD + dy), 0.4, color="ink", width=0.8, fill="white")
    bio.scale_bar(c, (-7, -2.6), 2, text="2 mm")


def cut(c):
    """A cross section: a wide pale vacuole and a thin outer layer with sacs of DNA. Right panel, not to scale."""
    R = 10.0
    c.circle((0, 0), R, fill=tint(LIVING, 0.6), color="ink", width=1.0)           # the outer living layer
    c.circle((0, 0), 0.82 * R, fill=tint(STORE, 0.86), color="muted", width=0.6)  # the wide vacuole
    rng = np.random.default_rng(3)
    marked = None
    for i in range(26):
        a = i * 2 * np.pi / 26
        rr = 0.91 * R
        p = (rr * np.cos(a), rr * np.sin(a))
        sac = i % 3 == 0
        c.circle(p, 0.5, color="ink", width=0.5, fill=tint(DNA, 0.5) if sac else "white")
        if sac and marked is None and a < np.pi / 2:
            marked = p
    c.label(marked, "DNA sac", pos="above right", math=False, size="footnotesize")
    c.text((0, 0), "vacuole", pos="center", color="muted", size="footnotesize")
    c.label((0, -R), r"3\,\mu\mathrm{m}", pos="below", size="footnotesize")
    bio.not_to_scale(c, (0, -R - 3.6))


@figure("c1-02-thiomargarita", size=(WIDE, 2.9), panels=2,
        alt="On the left a white thread stands on a brown leaf, with a bar of 2 millimetres, and buds at its "
            "tip. On the right a cut across it shows a wide pale vacuole and a thin outer layer with small dots, "
            "some marked as sacs with DNA. The layer is marked 3 micrometres.")
def thiomargarita(a, b):
    assert round(THREAD, 1) == 9.7
    whole(a)
    cut(b)
