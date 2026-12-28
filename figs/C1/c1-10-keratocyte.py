"""C1, Chapter 10, fig:keratocyte (05-how-a-cell-crawls.md). A fish keratocyte crawls over a marked line of actin
that stays fixed to the ground (theriot1991). Our own drawing, not to scale."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from _c1_10 import THREAD, actin, lead


CODE = "C1"


def fan(x, y):
    """The half-moon outline of a keratocyte from above, its broad front at the top."""
    t = np.linspace(-0.12, np.pi + 0.12, 60)
    front = np.stack([1.25 * np.cos(t), 0.82 * np.sin(t)], axis=1)
    rear = [(-1.1, -0.2), (-0.7, -0.17), (-0.35, -0.26), (0, -0.31), (0.35, -0.26), (0.7, -0.17), (1.1, -0.2)]
    return shape.spline(np.vstack([front, rear, front[:1]])) * 0.92 + np.array([x, y])


@figure("c1-10-keratocyte", size=(4.25, 2.35),
        alt="A fish keratocyte seen from above, a fan shape moving up towards its broad front, which is filled with a "
            "fine criss-cross net of actin. A short bright line of marked actin lies across the cell. A fainter "
            "outline shows the cell a few seconds later, moved up, with the bright line left behind near its first "
            "place over the ground.")
def keratocyte(c):
    inches(c, 4.25, 2.35)
    x, y, shift = 1.86, 0.62, 0.5
    now = fan(x, y)
    c.polygon(now, fill=tint("ink", 0.95), color=None)
    # The net: two sets of filaments that cross, at 35 degrees on each side of the direction of travel.
    for a in (55, 125):
        d = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
        for u in np.arange(-2.2, 2.2, 0.1):
            q = np.array([x + u, y + 0.3]) + np.linspace(-1.6, 1.6, 161)[:, None] * d
            ok = shape.inside(now, q) & (((q[:, 0] - x) / 1.08) ** 2 + ((q[:, 1] - y) / 0.69) ** 2 < 1) & (((q[:, 0] - x) / 0.62) ** 2 + ((q[:, 1] - y + 0.05) / 0.36) ** 2 > 1) & (q[:, 1] > y)
            if ok.sum() > 3:
                for part in np.split(np.flatnonzero(ok), np.flatnonzero(np.diff(np.flatnonzero(ok)) > 1) + 1):
                    if len(part) > 2:
                        c.segment(tuple(q[part[0]]), tuple(q[part[-1]]), color=THREAD, width=0.5)
    c.polygon(now, fill=None, color="ink", width=1.3)
    c.polygon(shape.place(shape.blob(0.36, 0.17), (x, y - 0.04)), fill=tint("dna", 0.7), color="dna", width=0.8)
    c.polygon(fan(x, y + shift), fill=None, color="muted", width=1.0, dash="dashed")
    c.segment((x - 0.62, y + 0.45), (x + 0.62, y + 0.45), color="accent", width=2.6)
    lead(c, (3.1, 1.92), (x + 0.62, y + shift + 0.66))
    lines(c, (3.12, 1.92), r"a few seconds\\later", pos="right", align="left", color="mutedtext", gap=0)
    lead(c, (3.1, 1.1), (x + 0.64, y + 0.45))
    lines(c, (3.12, 1.15), r"marked actin,\\left behind", pos="right", align="left", color="accent", gap=0)
    lead(c, (3.1, 0.62), (x + 0.95, y + 0.2))
    c.text((3.12, 0.62), "actin net", pos="right", color=THREAD, gap=0)
    lead(c, (3.1, 0.24), (x + 0.2, y - 0.08))
    c.text((3.12, 0.24), "nucleus", pos="right", color="dna", gap=0)
    c.arrow((0.3, 0.75), (0.3, 1.5), color="ink", width=1.5)
    lines(c, (0.32, 0.7), r"the cell\\moves", pos="below", gap=1.0)
