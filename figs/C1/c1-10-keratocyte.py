"""C1, Chapter 10, fig:keratocyte (05-how-a-cell-crawls.md). A fish keratocyte crawls over a marked line of actin
that stays fixed to the ground (theriot1991). Our own drawing, not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_10 import THREAD, smooth_arrow

CODE = "C1"


def fan(cx, cy):
    """The half-moon outline of a keratocyte, its broad front at the top."""
    top = [(9 * np.cos(t), 2 + 5 * np.sin(t)) for t in np.linspace(0, np.pi, 60)]
    bot = [(9 * np.cos(t), 2 + 1.6 * np.sin(t)) for t in np.linspace(np.pi, 2 * np.pi, 40)]
    return np.array(top + bot) + (cx, cy)


@figure("c1-10-keratocyte", size=(4.25, 2.6),
        alt="A fish keratocyte seen from above, a fan shape moving up towards its broad front, which is filled with a "
            "fine criss-cross net of actin. A short bright line of marked actin lies across the cell. A fainter "
            "outline shows the cell a few seconds later, moved up, with the bright line left behind near its first "
            "place over the ground.")
def keratocyte(c):
    shift = 8.0
    # the cell a few seconds later: a faint outline, moved forward
    c.path(fan(0, shift), color="muted", width=0.9, dash="dashed")
    c.text((0, shift + 4.0), "a few seconds later", pos="above", color="muted", size="footnotesize")
    # the cell now: a solid outline with the actin net in its broad front
    c.path(fan(0, 0), color="ink", width=1.3, fill=tint("ink", 0.96), closed=True)
    rng = np.random.default_rng(11)
    for _ in range(90):
        x = rng.uniform(-7.5, 7.5)
        y = rng.uniform(2.0, 6.0 - 0.03 * x * x)
        a = rng.uniform(0, np.pi)
        d = np.array([np.cos(a), np.sin(a)]) * 0.8
        c.segment((x - d[0], y - d[1]), (x + d[0], y + d[1]), color=THREAD, width=0.5)
    c.text((0, 4.9), "actin net", pos="center", color=THREAD)
    # the marked line of actin, fixed over the ground, in the accent
    c.segment((-4.5, 2.6), (4.5, 2.6), color="accent", width=2.4)
    c.text((5.0, 2.6), "marked actin,", pos="right", color="accent", size="footnotesize")
    c.text((5.0, 1.6), "left behind", pos="right", color="accent", size="footnotesize")
    # the cell moves forward
    smooth_arrow(c, (-9.5, 1), (-9.5, 6), color="ink", width=1.4)
    c.text((-9.7, 3.5), "the cell moves", pos="left", color="ink", size="footnotesize")
