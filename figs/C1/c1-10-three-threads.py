"""C1, Chapter 10, fig:three-threads (02-three-kinds-of-thread.md). The three threads of the cytoskeleton, side by
side at one scale. Our own drawing, to scale. One unit is one nanometre."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from _c1_10 import THREAD, actin, microtubule, mt_ring, rope, scalebar


CODE = "C1"

ACTIN, INTER, MT_OUT, MT_IN = 7.0, 10.0, 25.0, 15.0   # widths in nanometres
Y0, Y1 = 6.0, 58.0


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


@figure("c1-10-three-threads", size=(5.1, 2.85),
        alt="Three threads drawn side by side at the same scale, with a scale bar of 20 nanometres. Left: an"
            " actin filament, a thin solid cord of two strands of round beads twisted around each other, about 7"
            " nanometres wide. Middle: an intermediate filament, a thicker rope of many long chains wound"
            " together, about 10 nanometres wide, drawn with a gentle bend to show it is floppy. Right: a"
            " microtubule, a hollow straight tube built of 13 lengthwise rows of paired beads, about 25 nanometres"
            " wide, drawn straight and stiff, with its ring of 13 beads end on beside it.")
def three_threads(c):
    inches(c, 5.1, 2.85)
    s, y0, y1 = 0.046, 0.62, 2.42          # inches for one nanometre
    assert (ACTIN, INTER, MT_OUT, MT_IN) == (7, 10, 25, 15)
    at = (0.45, 1.5, 2.75)
    actin(c, at[0], y0, y1, ACTIN * s)
    rope(c, at[1], y0, y1, INTER * s, bow=0.09)
    microtubule(c, at[2], y0, y1, MT_OUT * s)
    ring = (4.32, 1.72)
    mt_ring(c, ring, MT_OUT * s, MT_IN * s)
    c.arrow((ring[0] - MT_IN * s / 2, ring[1]), (ring[0] + MT_IN * s / 2, ring[1]), color="ink", width=0.8, both=True)
    c.text(ring, "15 nm", pos="above", gap=1.5)
    for x, name, w in ((at[0], "actin", ACTIN), (at[1], r"intermediate", INTER), (at[2], "microtubule", MT_OUT)):
        c.text((x, 2.52), name, pos="above", color=THREAD, gap=0)
        c.arrow((x - w * s / 2, 0.5), (x + w * s / 2, 0.5), color="ink", width=0.8, both=True)
        c.text((x, 0.47), f"{w:.0f} nm", pos="below", gap=1.5)
    lines(c, (ring[0], ring[1] - 0.66), r"end on:\\13 rows", pos="below", color=THREAD, gap=0.5)
    scalebar(c, (4.32, 0.42), 20 * s, r"20\ \mathrm{nm}")
