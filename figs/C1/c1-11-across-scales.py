"""C1, Chapter 11, fig:across-scales. One idea at five sizes: many weak holds that share the load, from one bond to
one whole body. A drawing of our own, not to scale."""

import numpy as np

from _c1_11 import MATRIX, MEMBRANE, REACH

from bhb.figlib import figure, tint
from bhb.figlib.bio import not_to_scale

CODE = "C1"

STOPS = [8.0, 20.0, 32.0, 44.0, 56.0]


@figure("c1-11-across-scales", size=(5.25, 1.95), aspect="equal",
        alt="Five stops on a line of lengths, left to right: two proteins gripping across a gap of about 2 "
            "nanometres; a single cell with many such grips round it; a sheet of cells held, sealed and anchored; an "
            "organ, the skin, folded over a body; and a whole animal. A short label at each stop names what holds it.")
def across_scales(c):
    c.arrow((2.0, -5.0), (62.0, -5.0), color="muted", width=0.9)
    c.text((32.0, -6.2), r"\text{from one bond to one body}", pos="below", color="mutedtext")
    _bond(c, STOPS[0])
    _cell(c, STOPS[1])
    _sheet(c, STOPS[2])
    _organ(c, STOPS[3])
    _animal(c, STOPS[4])
    labels = [r"\text{one bond}", r"\text{one cell}", r"\text{a sheet}", r"\text{an organ}", r"\text{a body}"]
    for x, t in zip(STOPS, labels):
        c.text((x, -3.4), t, pos="below", color="ink")
    not_to_scale(c, (56.0, 5.0), pos="above")


def _bond(c, x):
    c.segment((x - 2.0, 1.0), (x, 1.0), color="accent", width=2.2)
    c.segment((x + 2.0, 1.0), (x, 1.0), color="accent", width=2.2)
    c.label((x, 3.6), r"\sim 2\ \mathrm{nm}", pos="above", color="accent", tick=True)


def _cell(c, x):
    c.circle((x, 1.0), 2.6, fill=tint(MEMBRANE, 0.85), color=MEMBRANE, width=1.0)
    for a in range(0, 360, 45):
        p = np.array([x, 1.0]) + 2.6 * np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
        q = np.array([x, 1.0]) + 3.4 * np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
        c.segment(p, q, color=REACH, width=1.4)


def _sheet(c, x):
    c.segment((x - 3.2, -1.2), (x + 3.2, -1.2), color=MATRIX, width=1.8)
    for i in range(4):
        cx = x - 3.0 + i * 2.0
        c.rounded_rect(cx, -1.0, cx + 1.6, 3.2, 0.4, fill=tint(MEMBRANE, 0.85), color=MEMBRANE, width=0.8)


def _organ(c, x):
    for dy, col in ((2.0, MATRIX), (1.0, MEMBRANE)):
        pts = [(x - 3.4 + 0.2 * i, dy + 0.5 * np.sin(i * 0.9)) for i in range(35)]
        c.polyline(pts, color=col, width=1.6)
    c.text((x, -1.4), r"\text{skin}", pos="below", color="mutedtext")


def _animal(c, x):
    c.spline([(x - 3.5, 0.5), (x - 3.0, 2.0), (x - 1.0, 2.6), (x + 1.5, 2.4), (x + 3.2, 1.2),
              (x + 3.6, 0.2), (x + 2.0, -0.2), (x - 2.5, -0.2), (x - 3.5, 0.5)],
             color="ink", width=1.2, closed=True, fill=tint(MEMBRANE, 0.6))
    c.circle((x + 2.8, 1.2), 0.25, color="ink")      # an eye
