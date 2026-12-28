"""C1, Chapter 13, fig:cytokinesis-compare. How the cytoplasm is cut in two, animal against plant, each in three
steps. The animal cell pinches inward with a contractile ring; the plant cell builds a new wall outward with a cell
plate. The ring and the plate, the structure that does the cut, are in the rust-red accent. Both cut in the middle.
A drawing of our own, schematic, not to scale."""

import math

import numpy as np

from _c1_kit import Part, inches
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from _c1_13 import CELL, CHROMO, ENVELOPE, FOLLOW, WALL, lead, nucleus, outline, stage, strands


CODE = "C1"


@figure("c1-13-cytokinesis-compare", size=(4.81, 3.5),
        alt="Two columns of three steps. Left, an animal cell with no wall: first a round cell with two nuclei; then "
            "a rust-red contractile ring across the middle with a shallow furrow; then a deep furrow nearly pinching "
            "the cell in two. Right, a plant cell drawn as a box with a thick wall: first two nuclei with small "
            "vesicles gathered on the midline; then a short rust-red cell plate growing from the centre; then the "
            "plate reaching the side walls, the box now two cells. The animal pinches inward, the plant builds a wall "
            "outward, and both cut in the middle.")
def cytokinesis_compare(c):
    inches(c, 4.81, 3.5)
    xa, xp = 1.12, 3.2
    c.text((xa, 3.24), "animal cell", pos="center")
    c.text((xp, 3.24), "plant cell", pos="center")
    for k, pinch in enumerate((0.0, 0.3, 0.84)):
        y = 2.58 - 1.04 * k
        c.text((0.1, y), str(k + 1), pos="center", color="accent")
        d = Part(c, (xa, y))
        c.polygon(np.array(outline(0.76 + 0.03 * k, 0.45, 0) if not k else outline(0.76 + 0.03 * k, 0.45, pinch) * [1, 1]) + (xa, y), fill=CELL, color="ink", width=1.4)
        for s in (-1, 1):
            nucleus(c, (xa + s * (0.42 + 0.02 * k), y), 0.19)
            strands(c, (xa + s * (0.42 + 0.02 * k), y), 0.19, [CHROMO] * 2, f"a{k}{s}")
        if k:                                               # the ring under the membrane, seen nearly from the side
            h = 0.45 * (1 - pinch) - 0.03
            w = 0.09 if k == 1 else 0.035
            q = [(xa + w * math.cos(t), y + h * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 60)]
            c.path(q, color="accent", width=2.0, closed=True)
        # The plant cell: a box with a stiff wall.
        a, b = 0.72, 0.43
        c.polygon(shape.place(shape.blob(a, b, rough=0, power=9, n=120), (xp, y)), fill=tint(WALL, 0.4), color="ink", width=0.8)
        c.polygon(shape.place(shape.blob(a - 0.07, b - 0.07, rough=0, power=9, n=120), (xp, y)), fill=CELL, color="ink", width=0.8)
        for s in (-1, 1):
            nucleus(c, (xp + s * 0.38, y), 0.18)
            strands(c, (xp + s * 0.38, y), 0.18, [CHROMO] * 2, f"p{k}{s}")
        if k == 0:
            rs = shape.rng("sacs")
            for j, v in enumerate(np.linspace(-0.17, 0.17, 6)):
                c.circle((xp + rs.uniform(-0.045, 0.045), y + v), 0.032, color="accent", width=0.8, fill=tint("accent", 0.7))
        elif k == 1:
            c.polygon(shape.place(shape.capsule(0.4, 0.05, 60), (xp, y), 90), fill=tint("accent", 0.4), color="accent", width=0.8)
            for v in (-0.26, 0.26):
                c.circle((xp + 0.01, y + v), 0.03, color="accent", width=0.8, fill=tint("accent", 0.7))
        else:
            c.polygon([(xp - 0.03, y - 0.37), (xp + 0.03, y - 0.37), (xp + 0.03, y + 0.37), (xp - 0.03, y + 0.37)], fill=tint("accent", 0.4), color="accent", width=0.8)
    for p, words, q in (((2.0, 1.94), "ring", (xa + 0.06, 1.77)), ((2.0, 0.92), "furrow", (xa + 0.06, 0.66)),
                        ((4.04, 2.98), "sacs", (xp + 0.07, 2.72)), ((4.04, 1.94), "plate", (xp + 0.04, 1.68)),
                        ((4.04, 0.92), "new wall", (xp + 0.04, 0.68))):
        lead(c, p, q)
        c.text(p, words, pos="right", gap=1)
