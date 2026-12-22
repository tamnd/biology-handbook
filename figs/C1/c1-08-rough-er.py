"""C1, Chapter 8, fig:rough-er. A sheet of the endoplasmic reticulum, folded in flattened sacs, with ribosomes as
dots on the outer (rough) face and a bare (smooth) patch. One ribosome is cut open to show a new chain threading
through a channel in the membrane into the lumen. Drawn to scale: one unit is one nanometre, with a 500 nm bar.

The sizes come from a standard cell-biology text (alberts2023): the membrane is about 5 nm thick and a ribosome is
about 25 to 30 nm wide. A drawing of our own, not a copy of any figure."""

import numpy as np

from bhb.figlib import HALF, figure, tint

from _c1_08 import CARGO, ER, RIBO

CODE = "C1"

MEMBRANE_NM = 5         # the thickness of the membrane, about 5 nm (alberts2023)
RIBO_NM = 28            # a ribosome is about 25 to 30 nm wide (alberts2023)
LUMEN_NM = 45           # the space inside a flattened sac
BAR_NM = 500            # the scale bar


def cisterna(c, y, x0, x1, rough_to):
    """One flattened sac from x0 to x1 at height y: two membranes 5 nm thick around a lumen, with ribosomes on the
    outer faces up to x = rough_to (the rest is the smooth face)."""
    half = LUMEN_NM / 2
    c.polygon([(x0, y - half), (x1, y - half), (x1, y + half), (x0, y + half)], fill=tint(ER, 0.6), color=None)
    for s in (+1, -1):
        c.spline([(x0, y + s * half), (x1, y + s * half)], color=ER, width=0.7, real=MEMBRANE_NM)
    x = x0 + RIBO_NM
    while x < rough_to:
        for s in (+1, -1):
            c.circle((x, y + s * (half + RIBO_NM / 2)), RIBO_NM / 2, fill=tint(RIBO, 0.3), color=RIBO, width=0.4)
        x += RIBO_NM + 16


@figure("c1-08-rough-er", size=(HALF, 2.5),
        alt="A stack of flat parallel membrane sheets, each studded on its outer face with small dark dots. The dots "
            "are ribosomes. Between the sheets is a narrow space marked as the inside.")
def rough_er(c):
    assert MEMBRANE_NM == 5 and 25 <= RIBO_NM <= 30 and BAR_NM == 500
    cisterna(c, 150, -250, 250, rough_to=60)               # the right part of the top sac is the smooth face
    cisterna(c, 0, -250, 250, rough_to=250)
    cisterna(c, -150, -250, 250, rough_to=250)

    # one ribosome, cut open, on the top sac: a large and a small lobe, a channel, and the new chain going in
    bx, by = -150, 150 + LUMEN_NM / 2
    c.circle((bx, by + 34), 34, fill=tint(RIBO, 0.45), color=RIBO, width=0.7)
    c.circle((bx, by + 16), 22, fill=tint(RIBO, 0.25), color=RIBO, width=0.7)
    c.segment((bx - 7, by), (bx - 7, by - 24), color="white", width=3)      # the channel, a gap in the membrane
    c.segment((bx + 7, by), (bx + 7, by - 24), color="white", width=3)
    chain = [(bx, by + 40), (bx, by + 8), (bx - 2, by - 10), (bx + 3, by - 30), (bx - 4, by - 42)]
    c.polyline(chain, color=CARGO, width=1.2)

    c.label((bx, by + 70), "ribosome", pos="above", color=RIBO, math=False)
    c.label((bx - 10, by - 42), "new chain", pos="left", color=CARGO, math=False)
    c.label((250, 0), "lumen", pos="right", color=ER, math=False)
    c.label((230, 150 + LUMEN_NM / 2 + 40), "smooth face", pos="above", math=False)
    c.label((-150, -150 - LUMEN_NM / 2 - RIBO_NM - 6), "rough face", pos="below", math=False)

    y = -260
    c.segment((-250, y), (-250 + BAR_NM, y), color="ink", width=1.6)
    c.text((-250 + BAR_NM / 2, y), "500 nm", pos="below")
