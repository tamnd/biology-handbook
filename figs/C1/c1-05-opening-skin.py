"""C1, Chapter 5, fig:opening-skin. A zoom in three steps, from a whole cell to the lipid bilayer.

Each frame has its own scale bar, because each is a much larger view than the one before; the drawing units are not
the same from frame to frame. The cell is drawn about 20 micrometres wide, an everyday animal cell, not a measured
number. The membrane is about 4 nm thick (mitra2004).
"""

import numpy as np

from bhb.figlib import FULL, figure

from _c1_05 import CODE, PROTEIN, bilayer, lipid, protein_blob  # noqa: F401

ACCENT = "accent"


def frame(c, x0, y0, x1, y1):
    c.rounded_rect(x0, y0, x1, y1, 0.12, color="muted", width=0.6)


def bar(c, p, length, text):
    x, y = p
    c.segment((x, y), (x + length, y), width=2.0)
    c.label((x + length / 2, y), text, pos="below", math=False)


def zoom_box(c, centre, s):
    x, y = centre
    c.rounded_rect(x - s, y - s, x + s, y + s, 0.03, color=ACCENT, width=1.0)


@figure("c1-05-opening-skin", size=(FULL, 1.95),
        alt="A zoom in three steps. A whole round cell, then a small square of its edge as a thin double line, then "
            "that line up close: two rows of lipids tail to tail with a few protein blobs set in them and one resting "
            "on top.")
def opening_skin(c):
    # frame 1: the whole cell, about 20 micrometres, bar 5 micrometres
    frame(c, 0, 0, 3.2, 3.4)
    cell_d = 2.3
    c.circle((1.6, 2.0), cell_d / 2, width=1.1)
    c.circle((1.4, 2.1), 0.42, color="muted", width=0.9)
    bar(c, (1.3, 0.52), cell_d * 5 / 20, "5 µm")
    assert round(cell_d * 5 / 20 / cell_d * 20) == 5
    zc1 = (2.41, 2.81)
    zoom_box(c, zc1, 0.32)

    # frame 2: a small square of the edge, a thin double line, bar 100 nm
    frame(c, 4.5, 0.4, 7.1, 3.0)
    a, b = np.array([4.75, 1.3]), np.array([6.85, 2.1])
    u = (b - a) / np.hypot(*(b - a))
    perp = np.array([-u[1], u[0]])
    for off in (0.035, -0.035):
        pts = [(1 - t) * a + t * b + perp * (off + 0.03 * np.sin(6 * np.pi * t)) for t in np.linspace(0, 1, 24)]
        c.path(pts, color="membrane", width=0.8)
    bar(c, (5.45, 0.92), 0.7, "100 nm")
    zc2 = (5.75, 1.6)
    zoom_box(c, zc2, 0.28)

    # frame 3: the bilayer up close, lipids tail to tail with proteins, bar 4 nm
    x0, x1 = 8.9, 11.6
    frame(c, 8.4, 0, 12.1, 3.4)
    ymid, length = 1.95, 0.42
    bilayer(c, x0, x1, ymid, 0.3, length, head_r=0.1, tail_len=0.26, width=0.8,
            skip=[(xp, 0.24) for xp in (9.5, 10.4, 11.2)])
    for xp in (9.5, 10.4, 11.2):
        protein_blob(c, (xp, ymid), 0.34, 2 * length + 0.5, width=0.9)
    protein_blob(c, (9.95, ymid + length + 0.45), 0.5, 0.42, width=0.9)
    bar(c, (9.83, 0.75), 2 * length, "4 nm")

    # the thin lines that link each frame to the small part of the one before
    for corner in ((zc1[0] + 0.32, zc1[1] + 0.32), (zc1[0] + 0.32, zc1[1] - 0.32)):
        c.segment(corner, (4.5, 2.95 if corner[1] > zc1[1] else 0.45), color="muted", width=0.5, dash="dashed")
    for corner in ((zc2[0] + 0.28, zc2[1] + 0.28), (zc2[0] + 0.28, zc2[1] - 0.28)):
        c.segment(corner, (8.4, 3.35 if corner[1] > zc2[1] else 0.05), color="muted", width=0.5, dash="dashed")
