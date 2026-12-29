"""A2, Chapter 10, fig:a2-10-summary (summary.md). The two loops of the blood with the numbers of the chapter."""

import numpy as np

from _a2_10 import BRIGHT, DARK, MEAT, At, closed, head, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55
CX = W / 2


def net(c, y, wide, high):
    """Fine vessels between a dark end and a bright end: bright on the right, dark on the left."""
    for v in np.linspace(-1, 1, 6):
        q = sh.spline([(CX - wide, y), (CX - wide * 0.55, y + v * high), (CX + wide * 0.55, y + v * high), (CX + wide, y)], 12)
        n = len(q) // 2
        c.path(q[:n + 1], color=DARK, width=2.0)
        c.path(q[n:], color=BRIGHT, width=2.0)


@figure("a2-10-summary", size=(W, H), aspect="equal",
        alt="A ring with two loops. In the middle the two halves of the heart. The upper loop leads from the right half through the lungs to the left half, with a mean "
            "pressure of 14 millimetres of mercury. The lower loop leads from the left half through the arteries, with 93 millimetres of mercury, the arterioles, the "
            "capillaries, with 0.03 centimetres a second, and the veins back to the right half. In the lungs each litre of blood takes up 50 millilitres of oxygen, and "
            "in the body it gives them off. Beside the heart stands 5 litres a minute on each side.")
def summary(c):
    c.view(0, W, 0, H)
    top, low, mid = 3.02, 0.48, 1.80
    net(c, top, 0.62, 0.17)
    net(c, low, 0.62, 0.17)
    a = At(c, 0, 0)
    r = 1.02
    for s, y, fill in ((-1, top, DARK), (1, top, BRIGHT), (-1, low, DARK), (1, low, BRIGHT)):
        u = 1 if y == top else -1
        x0 = CX + s * 0.30
        way = [(x0, mid + u * 0.10), (x0 + s * 0.10, mid + u * 0.48), (CX + s * r, mid + u * 0.70), (CX + s * (r + 0.02), mid + u * 1.02), (CX + s * 0.86, y - u * 0.02), (CX + s * 0.58, y)]
        a.pipe(way, 0.15, fill, 0.03)
        p = sh.spline(way, 14)
        p = p[int(0.30 * len(p)):int(0.62 * len(p))]
        c.path(p if s * u < 0 else p[::-1], color="white", width=1.7, arrow="->")
    # the heart as two rooms side by side
    c.polygon(closed([(CX - 0.60, mid + 0.30), (CX, mid + 0.36), (CX + 0.60, mid + 0.30), (CX + 0.62, mid - 0.10), (CX + 0.10, mid - 0.50), (CX - 0.52, mid - 0.18)]), fill=MEAT, color="ink", width=1.1)
    c.polygon(closed([(CX - 0.48, mid + 0.20), (CX - 0.12, mid + 0.22), (CX - 0.08, mid - 0.26), (CX - 0.42, mid - 0.10)]), fill=DARK, color="ink", width=0.8)
    c.polygon(closed([(CX + 0.44, mid + 0.20), (CX + 0.12, mid + 0.22), (CX + 0.12, mid - 0.30), (CX + 0.44, mid - 0.08)]), fill=BRIGHT, color="ink", width=0.8)
    head(c, CX, top + 0.34, "the lungs")
    say(c, CX, top - 0.32, "+50 mL O₂ per litre")
    say(c, CX, low + 0.32, "−50 mL O₂ per litre")
    head(c, CX, low - 0.34, "the body: capillaries, 0.03 cm a second")
    for x, t in ((CX - 0.72, "right half|5 L a minute"), (CX + 0.72, "left half|5 L a minute")):
        for k, words in enumerate(t.split("|")):
            say(c, x, mid + 0.09 - 0.18 * k, words, pos="left" if x < CX else "right")
    say(c, 1.44, top - 0.08, "14 mmHg", pos="left")
    say(c, W - 1.44, low + 0.52, "arteries, 93 mmHg", pos="right")
    say(c, W - 1.44, low + 0.14, "arterioles", pos="right")
    say(c, 1.44, low + 0.30, "veins", pos="left")
