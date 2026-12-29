"""F5, Chapter 3, fig:f5-03-chapter-map. The seven stops of the chapter."""

import math

from _f5_03 import CODE, cup, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("A path with seven round icons. One, a staircase with a smooth curve: from a step to a rate. Two, a box with an"
       " arrow in and an arrow out: read the equation. Three, a falling curve: equal shares. Four, a falling straight"
       " line on ruled paper: test on log paper. Five, a curve that rises to a dashed line: make and lose. Six, a cup:"
       " tea cools by its gap. Seven, a balance: check the units.")

STOPS = (("from a step", "to a rate"), ("read the", "equation"), ("equal", "shares"), ("test on", "log paper"),
         ("make", "and lose"), ("tea cools", "by its gap"), ("check", "the units"))
R = 0.31


def icon(c, k, x, y):
    def curve(f, **kw):
        c.path([(x - 0.18 + 0.36 * i / 40, y - 0.17 + 0.34 * f(i / 40)) for i in range(41)], width=1.2, **kw)

    if k == 0:
        pts = []
        for i in range(4):
            a, b = 1.4 ** i - 1, 1.4 ** (i + 1) - 1
            pts += [(x - 0.2 + 0.1 * i, y - 0.17 + 0.12 * a), (x - 0.1 + 0.1 * i, y - 0.17 + 0.12 * a)]
            if i < 3:
                pts.append((x - 0.1 + 0.1 * i, y - 0.17 + 0.12 * b))
        c.path(pts, color="muted", width=0.9)
        c.path([(x - 0.2 + 0.4 * i / 40, y - 0.17 + 0.12 * (1.4 ** (4 * i / 40) - 1)) for i in range(41)], width=1.2)
    elif k == 1:
        c.rounded_rect(x - 0.09, y - 0.08, x + 0.09, y + 0.08, 0.03, width=1.1, fill="white")
        c.arrow((x - 0.27, y), (x - 0.1, y), width=1.0)
        c.arrow((x + 0.1, y), (x + 0.27, y), width=1.0)
    elif k == 2:
        curve(lambda t: math.exp(-3 * t))
    elif k == 3:
        for h in (0.0, 0.3, 0.48, 0.6, 0.7, 0.78, 0.85, 0.9, 0.95, 1.0):
            yy = y - 0.17 + 0.34 * h
            d = 0.93 * math.sqrt(R ** 2 - (yy - y) ** 2)
            c.segment((x - d, yy), (x + d, yy), color="muted", width=0.4)
        curve(lambda t: 1 - t)
    elif k == 4:
        c.segment((x - 0.22, y + 0.11), (x + 0.22, y + 0.11), color="muted", width=0.9, dash="dashed")
        curve(lambda t: 0.8 * (1 - math.exp(-4 * t)))
    elif k == 5:
        cup(c, x - 0.03, y - 0.15, 0.27, steam=True)
    else:
        c.segment((x, y - 0.18), (x, y + 0.14), width=1.1)
        c.segment((x - 0.1, y - 0.18), (x + 0.1, y - 0.18), width=1.1)
        c.segment((x - 0.18, y + 0.12), (x + 0.18, y + 0.12), width=1.1)
        for s in (-0.18, 0.18):
            c.path([(x + s - 0.07, y - 0.04), (x + s, y + 0.12), (x + s + 0.07, y - 0.04)], width=0.5)
            c.arc((x + s, y - 0.04), 0.07, 180, 360, width=0.9, closed=True, fill=tint("ink", 0.6))


@figure("f5-03-chapter-map", size=(w(1), 1.35), alt=ALT)
def chapter_map(c):
    c.view(0, 5.17, 0, 1.23)
    y = 0.86
    c.path([(0.0, y), (5.17, y)], color="muted", width=1.2, arrow="->")
    for k, (one, two) in enumerate(STOPS):
        x = 0.37 + 0.735 * k
        c.circle((x, y), R, color="muted", width=0.8, fill=tint("ink", 0.95))
        icon(c, k, x, y)
        c.text((x, 0.36), "\\strut " + one)
        c.text((x, 0.2), "\\strut " + two)
