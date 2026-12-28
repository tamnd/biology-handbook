"""C1, Chapter 16, fig:blood-tree. The blood family tree: one slow stem cell feeds the myeloid and lymphoid branches.
Schematic, not to scale. The stem-cell division rate is from catlin2011."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure

from _c1_16 import COMMIT, STEM, cell, loop, platelets, red, w, white

CODE = "C1"


@figure("c1-16-blood-tree", size=(w(0.95), 3.55), alt="A tree. At the root, one blood stem cell with a loop arrow for self-renewal. It splits into a myeloid "
            "branch and a lymphoid branch. The myeloid branch leads to red blood cells, platelets, a neutrophil, an "
            "eosinophil, a basophil and a macrophage. The lymphoid branch leads to a B cell, a T cell and a natural "
            "killer cell. Cells grow more specialised from root to tip.")
def blood_tree(c):
    inches(c, w(0.95), 3.55)
    s, x0, x1, x2 = 0.0195, 0.55, 1.95, 3.25
    names = (("red blood cells", lambda p: red(c, p, 0.027)), ("platelets", lambda p: platelets(c, p, 0.027)),
             ("neutrophil", lambda p: white(c, p, s)), ("eosinophil", lambda p: white(c, p, s, kind="eosinophil")),
             ("basophil", lambda p: white(c, p, s, kind="basophil")),
             ("macrophage", lambda p: white(c, p, s, 16, kind="macrophage")), ("B cell", lambda p: white(c, p, s, 9.5, kind="B")),
             ("T cell", lambda p: white(c, p, s, 9.5, kind="T")), ("natural killer cell", lambda p: white(c, p, s, 12, kind="NK")))
    ys = [3.26 - 0.38 * k - (0.06 if k > 5 else 0) for k in range(9)]
    up, low = sum(ys[:6]) / 6, sum(ys[6:]) / 3
    root = (x0, 1.62)

    def branch(p, q, **kw):
        t = np.linspace(0, 1, 16)
        e = t * t * (3 - 2 * t)
        c.path([(p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * v) for u, v in zip(t, e, strict=True)], **kw)
    for y, name in ((up, "myeloid"), (low, "lymphoid")):
        branch((x0 + 0.3, root[1]), (x1 - 0.22, y), arrow="->", color=COMMIT, width=1.3)
    for k, (name, draw) in enumerate(names):
        branch((x1 + 0.2, up if k < 6 else low), (x2 - 0.22, ys[k]), color="muted", width=0.7)
        draw(np.array((x2, ys[k])))
        c.text((x2 + 0.24, ys[k]), name, pos="right")
    cell(c, root, 0.25, STEM, "root")
    loop(c, root, 0.25)
    lines(c, (x0, root[1] - 0.27), r"blood\\stem cell", pos="below", color=STEM)
    for y, name in ((up, "myeloid"), (low, "lymphoid")):
        cell(c, (x1, y), 0.18, COMMIT, name)
        c.text((x1, y - 0.19), name, pos="below", color=COMMIT)
    lines(c, (0.0, 3.1), r"the stem cell divides\\about once a year", pos="right", align="left", color="mutedtext")
    lines(c, (0.0, 0.2), r"the cells near the tips\\divide in hours", pos="right", align="left", color="mutedtext")
