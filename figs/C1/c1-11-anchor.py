"""C1, Chapter 11, fig:anchor. How an integrin anchors a cell, in the four steps of mech:anchor: one integrin grips
the mat, many gather to share the pull, the inside ties through a plaque to actin and keratin, and the whole chain
runs unbroken from the skeleton to the mat. A drawing of our own, not to scale."""


import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from _c1_11 import ACTIN, CELL, KERATIN, MATRIX, REACH, box, integrin, lead, mat, skin_h

CODE = "C1"

PANELS = 4          # one step of the picture for each step of the mechanism


@figure("c1-11-anchor", size=(4.5, 2.2), alt="Four numbered panels. One: a single integrin in the membrane reaches down and grips a strand of the "
            "laminin and collagen net of the basement membrane. Two: many integrins gather at one spot and grip the "
            "mat together, so the pull is shared. Three: inside the cell, the integrins tie through a plaque to the "
            "skeleton, to actin at a focal adhesion and to keratin at a hemidesmosome. Four: the whole chain runs "
            "unbroken from the skeleton, through the membrane, into the mat, so the cell is held down.")
def anchor(c):
    inches(c, 4.5, 2.2)
    for k, words in enumerate(("one grip", "pull shared", r"tied to\\the skeleton", "held down")):
        x = 0.52 + 1.115 * k
        last = k == 3
        box(c, x - 0.48, 0.98, x + 0.48, 1.8, fill=CELL, color=None)
        mat(c, x - 0.48, x + 0.48, 0.5, 0.74)
        skin_h(c, 0.98, x - 0.48, x + 0.48)
        col = "accent" if last else REACH
        groups = {0: (0.0,), 1: (-0.2, -0.1, 0, 0.1, 0.2), 2: (-0.3, -0.2, 0.17, 0.25, 0.33), 3: (-0.3, -0.2, 0.17, 0.25, 0.33)}[k]
        for u in groups:
            integrin(c, x + u, 0.62, 1.12, 0.05 if u < 0.1 or k < 2 else 0.035, color=col if k != 0 else "accent", width=1.4)
        if k >= 2:
            c.polygon(shape.place(shape.blob(0.13, 0.04), (x - 0.25, 1.15)), fill=tint(col, 0.6), color=col, width=0.9)
            for j in range(3):
                c.path(shape.spline(np.array([(x - 0.46, 1.4 + 0.04 * j), (x - 0.3, 1.19 + 0.04 * j), (x - 0.2, 1.19 + 0.04 * j), (x - 0.04, 1.4 + 0.04 * j)])),
                       color=col if last else ACTIN, width=1.3)
            t = np.linspace(-1, 1, 24)
            c.polyline(np.stack([x + 0.25 + 0.12 * t, 1.17 + 0.42 * t ** 2], axis=1), color=col if last else KERATIN, width=1.7)
            box(c, x + 0.1, 1.11, x + 0.4, 1.18, fill=col if last else KERATIN, color=None)
        c.text((x - 0.48, 1.95), str(k + 1), pos="right", color="accent", gap=0)
        lines(c, (x, 0.42), words, pos="below", gap=0)
    lead(c, (2.6, 1.86), (2.6, 1.42))
    c.text((2.58, 1.86), "actin", pos="above", color=ACTIN, gap=0.5)
    lead(c, (3.05, 1.86), (3.08, 1.58))
    c.text((3.09, 1.86), "keratin", pos="above", color=KERATIN, gap=0.5)
    c.text((0.2, 1.42), "inside", pos="center", color="mutedtext")
    c.text((0.06, 0.845), "mat", pos="right", color=MATRIX, gap=0)
