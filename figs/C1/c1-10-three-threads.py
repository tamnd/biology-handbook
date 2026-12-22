"""C1, Chapter 10, fig:three-threads (02-three-kinds-of-thread.md). The three threads of the cytoskeleton, side by
side at one scale. Our own drawing, to scale. One unit is one nanometre."""

import numpy as np

from bhb.figlib import figure

from _c1_10 import THREAD, bead, mt_ring, scalebar

CODE = "C1"

ACTIN, INTER, MT_OUT, MT_IN = 7.0, 10.0, 25.0, 15.0   # widths in nanometres
Y0, Y1 = 6.0, 58.0


def actin(c, cx):
    """A thin solid cord of two strands of round beads twisted gently, drawn straight and vertical."""
    r = ACTIN / 4
    amp = ACTIN / 2 - r
    ys = np.arange(Y0, Y1, r * 1.05)
    for s in (1, -1):
        for y in ys:
            x = cx + s * amp * np.cos(2 * np.pi * (y - Y0) / 11.0)
            bead(c, (x, y), r, k=0.5 if s > 0 else 0.33)


def intermediate(c, cx):
    """A thicker rope of many long chains wound together, with a gentle bend to show it is floppy."""
    ys = np.linspace(Y0, Y1, 80)
    sag = 2.2 * np.sin(np.pi * (ys - Y0) / (Y1 - Y0))
    from bhb.figlib import tint
    edge_l = np.stack([cx + sag - INTER / 2, ys], axis=1)
    edge_r = np.stack([cx + sag + INTER / 2, ys], axis=1)
    c.path(np.vstack([edge_l, edge_r[::-1]]), color=None, fill=tint(THREAD, 0.82), closed=True, smooth=True)
    for frac in (-0.5, -0.17, 0.17, 0.5):
        xs = cx + sag + frac * INTER + 0.14 * INTER * np.sin(2 * np.pi * (ys - Y0) / 8.0 + frac * 8)
        c.path(np.stack([xs, ys], axis=1), color=THREAD, width=1.0, smooth=True)


def microtubule(c, cx):
    """A wide straight hollow tube, its wall two rows of paired beads, the hollow channel visible."""
    wall = (MT_OUT - MT_IN) / 2
    r = wall / 2
    for xc in (cx - MT_IN / 2 - r, cx + MT_IN / 2 + r):
        for y in np.arange(Y0 + r, Y1, 2 * r + 0.1):
            bead(c, (xc, y), r, k=0.5)
    for dx in (MT_OUT / 2, MT_IN / 2, -MT_IN / 2, -MT_OUT / 2):
        c.segment((cx + dx, Y0), (cx + dx, Y1), color=THREAD, width=0.8)


def width_mark(c, cx, w, y, text):
    c.arrow((cx - w / 2, y), (cx + w / 2, y), color="ink", width=0.7, both=True)
    c.label((cx, y), text, pos="below", gap=3)


@figure("c1-10-three-threads", size=(5.0, 2.6),
        alt="Three threads side by side at one scale, with a 20 nanometre scale bar. Left: an actin filament, a thin "
            "twisted cord of two bead strands, 7 nanometres wide. Middle: an intermediate filament, a thicker rope "
            "with a gentle bend, 10 nanometres wide. Right: a microtubule, a hollow tube 25 nanometres wide with a "
            "15 nanometre channel, with a cut-away ring of 13 rows seen end on.")
def three_threads(c):
    assert (ACTIN, INTER, MT_OUT, MT_IN) == (7.0, 10.0, 25.0, 15.0)
    ax, ix, mx, rx = 5.0, 24.0, 48.0, 84.0
    actin(c, ax)
    intermediate(c, ix)
    microtubule(c, mx)
    c.text((ax, Y1 + 3), "actin", pos="above", color=THREAD)
    c.text((ix, Y1 + 3), "intermediate", pos="above", color=THREAD)
    c.text((mx, Y1 + 3), "microtubule", pos="above", color=THREAD)
    width_mark(c, ax, ACTIN, Y0 - 3, r"7\ \mathrm{nm}")
    width_mark(c, ix, INTER, Y0 - 3, r"10\ \mathrm{nm}")
    width_mark(c, mx, MT_OUT, Y0 - 3, r"25\ \mathrm{nm}")
    c.label((mx + MT_OUT / 2 + 1, (Y0 + Y1) / 2), r"15\ \mathrm{nm}", pos="right", color="ink", size="footnotesize")
    # the cut-away ring, seen end on, in the accent: the distinctive 13 rows
    mt_ring(c, rx, 44.0, MT_OUT, MT_IN, color="accent")
    c.text((rx, 44.0 - MT_OUT / 2 - 1), "13 rows", pos="below", color="accent")
    scalebar(c, (rx - 10, Y0 - 3), 20, r"20\ \mathrm{nm}")
