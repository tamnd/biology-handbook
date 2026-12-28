"""C1, Chapter 11, fig:gap-junction. A connexon seen from above, and two connexons facing across the gap to make one
tunnel between the insides of two cells. One drawn unit is one nanometre, so the pore is to scale. A drawing of our
own.

Numbers [maeda2009]: the pore mouth is about 4 nm and narrows to about 1.4 nm. The size limit is about 1 kDa
[alberts2023]."""

import numpy as np


from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from bhb.figlib import physics as ph
from _c1_11 import MEMBRANE, PORE, SMALL, box, cell, lead, pore, skin_h

CODE = "C1"

MOUTH, NARROW = 4.0, 1.4      # the pore mouth and its narrowest point, in nanometres [maeda2009]
assert MOUTH == 4.0 and NARROW == 1.4


@figure("c1-11-gap-junction", size=(4.5, 2.95), alt="Left, six connexin proteins seen from above, arranged in a ring around a central pore: a connexon. "
            "Right, two connexons seen from the side, facing across a small gap, their pores lined up into one tunnel "
            "that runs from the inside of the upper cell to the inside of the lower cell. A small molecule passes "
            "through; a large folded protein is too wide and stays. A double arrow marks the narrowest point as 1.4 "
            "nanometres and the mouth as 4 nanometres.")
def gap_junction(c):
    inches(c, 4.5, 2.95)
    s, y, x = 0.11, 1.2, 2.75               # inches for one nanometre; the middle of the tunnel
    # Left: one connexon from above, a ring of six round the pore.
    for a in range(0, 360, 60):
        t = np.radians(a)
        c.circle((0.6 + 0.32 * np.cos(t), y + 0.32 * np.sin(t)), 0.165, fill=tint(PORE, 0.5), color=PORE, width=1.0)
    lines(c, (0.6, 0.62), r"six connexins:\\one connexon", pos="below", gap=0)
    lead(c, (0.6, 1.84), (0.6, y))
    c.text((0.6, 1.84), "pore", pos="above", gap=1)
    # Right: the tunnel from the side, through both membranes and the gap.
    for way in (-1, 1):
        skin_h(c, y + way * 0.41, 1.72, 3.78, wide=0.4)
    box(c, x - 0.3, y - 0.9, x + 0.3, y + 0.9, fill="white", color=None)
    neck, mouth, wide = 0.7 * s, 2.0 * s, 4.6 * s
    for side in (-1, 1):
        for way in (-1, 1):
            wall = [(wide * 0.8, 0.012), (1.35 * s, 0.012), (1.35 * s, 0.24), (neck, 0.45), (neck, 0.6), (mouth, 0.9), (wide * 0.8, 0.9), (wide, 0.75), (wide, 0.2)]
            c.polygon([(x + side * u, y + way * v) for u, v in wall], fill=tint(PORE, 0.5), color=PORE, width=1.0)
    lump = shape.place(shape.blob(0.3, 0.24, rough=0.16, rs=shape.rng("lump")), (x - 0.42, y + 1.25))
    c.polygon(lump, fill=tint("protein", 0.5), color="protein", width=1.0)
    lead(c, (1.95, 2.5), (x - 0.7, 2.47))
    lines(c, (1.93, 2.5), r"protein:\\too wide", pos="left", color="protein", gap=0)
    path = [(x + 0.16, y + 1.3), (x + 0.03, y + 1.0), (x, y + 0.5), (x, y - 0.5), (x + 0.02, y - 1.08)]
    c.path(shape.spline(np.array(path)), color=SMALL, width=1.1, arrow="->")
    c.circle(path[0], 0.055, fill=tint(SMALL, 0.35), color=SMALL, width=0.9)
    lead(c, (3.18, y + 1.3), (x + 0.22, y + 1.3))
    lines(c, (3.2, y + 1.3), r"small molecule", pos="right", color=SMALL, gap=0)
    c.arrow((x - neck, y - 0.53), (x + neck, y - 0.53), color="accent", width=1.0, both=True)
    lead(c, (3.4, 0.36), (x + neck + 0.02, y - 0.53))
    c.text((3.42, 0.32), "1.4 nm", pos="right", color="accent", gap=0)
    for v, words in ((y + 0.41, r"upper\\membrane"), (y, "gap"), (y - 0.41, r"lower\\membrane")):
        lines(c, (3.82, v), words, pos="right", align="left", color=MEMBRANE if words != "gap" else "ink", gap=0)
    c.text((2.17, 1.95), "inside", pos="left", color="mutedtext", gap=0)
    c.text((2.17, 0.42), "inside", pos="left", color="mutedtext", gap=0)
