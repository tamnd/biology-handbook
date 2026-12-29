"""L1, Chapter 3, fig:l1-03-light-in-ponds (04-light-that-others-take.md). Two ponds of 1 m with halving depths of 1.0 and 0.2 m (made up); the dashed line is the mean of Duarte 1991, 11 percent."""

import numpy as np

from _l1_03 import CODE, RIVER, SOIL, blade, frame, w  # noqa: F401
from bhb.figlib import figure, tint

GREEN_WATER = tint("plastid", 0.72)


def light(z, h):
    return 100 * 0.5 ** (z / h)


def pond(c, water):
    c.view(0, 1.5, 0, 2.05)
    c.polygon([(0.05, 0.05), (1.45, 0.05), (1.45, 1.86), (1.34, 1.86), (1.22, 0.30), (0.28, 0.30), (0.16, 1.86), (0.05, 1.86)], fill=SOIL, color="ink", width=0.8)
    c.polygon([(0.28, 0.31), (1.22, 0.31), (1.332, 1.76), (0.168, 1.76)], fill=water, color=None)
    c.segment((0.168, 1.76), (1.332, 1.76), color="water", width=1.1)


@figure("l1-03-light-in-ponds", size=(w(1), 2.75), panels=3, cols=3, aspect="auto",
        alt="Two drawings of ponds in section and a chart beside them. In the clear pond on the left the water is pale, and four plants with long leaves stand on the bottom. In the green pond in the "
            "middle the water is full of small green dots, and the bottom is bare. The chart on the right has light in percent across, from 0 to 100, and depth down, from 0 to 1 metre. The curve "
            "of the clear pond falls to 50 percent at the bottom. The curve of the green pond falls steeply, crosses a dashed line at 11 percent at 0.64 metres, and is near 3 percent at the bottom.")
def ponds(a, b, c):
    pond(a, RIVER)
    for x, s in ((0.43, 0.62), (0.64, 0.95), (0.86, 0.80), (1.07, 0.58)):
        for ang, bow in ((102, 14), (90, -8), (78, -16)):
            blade(a, x, 0.31, s * (0.8 if ang != 90 else 1), ang, bow, 1.5)
    a.caption = "clear water"
    pond(b, GREEN_WATER)
    rs = np.random.RandomState(4)
    for i in range(12):
        for k in range(16):
            x, y = 0.2 + 0.1 * i + rs.uniform(-0.03, 0.03), 0.39 + 0.086 * k + rs.uniform(-0.025, 0.025)
            if abs(x - 0.75) < 0.42 + 0.112 * (y - 0.31) / 1.45:
                b.point((x, y), color="plastid", r=0.8)
    b.caption = "green water"
    z = np.linspace(0, 1, 60)
    frame(c, (0, 100), (-1, 0), "", "", xticks=(), yticks=(0, -0.5, -1), yticklabels=("0", "0.5", "1"), over=(0.0, 0.0))
    for x in (0, 50, 100):
        c.text((x, -1), str(x), pos="below", gap=4, size="footnotesize")
        c.segment((x, -1), (x, -1.02), color="ink", width=0.6)
    c.segment((0, 0), (100, 0), color="water", width=1.1)
    c.segment((11, 0), (11, -1), color="ink", width=0.8, dash="dashed")
    c.path([(light(u, 1.0), -u) for u in z], color="water", width=1.7)
    c.path([(light(u, 0.2), -u) for u in z], color="plastid", width=1.7)
    c.point((light(0.2 * np.log2(100 / 11), 0.2), -0.2 * np.log2(100 / 11)), color="ink", r=2.0)
    c.text((66, -0.72), "clear", pos="right", gap=2)
    c.text((34, -0.36), "green", pos="right", gap=0)
    c.text((13, -0.90), "11", pos="right", gap=1)
    c.text((0, 0), "depth (m)", pos="above right", gap=4, color="mutedtext")
    c.text((50, -1), "light (percent)", pos="below", gap=16, color="mutedtext")
    c.caption = "the light"
