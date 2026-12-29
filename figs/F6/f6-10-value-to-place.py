"""F6, Chapter 10, fig:f6-10-value-to-place (01-from-number-to-place-on-paper.md). One value on its way to the paper."""

from _f6_10 import code, head, mark, put, rect, ruler, say, sh, w
from bhb.figlib import figure, tint

PANELS = 3
W, H = w(1), 3.40
L, R = 1.62, 4.62
P = L + 11 / 65 * (R - L)


@figure("f6-10-value-to-place", size=(W, H), aspect="equal",
        alt="Three panels under one another. Panel 1: an axis in mm from 170 to 235 with a flipper laid along it, whose "
            "tip stands at 181. Panel 2: a bar from share 0 to share 1, filled up to 0.169. Panel 3: an axis of paper "
            "steps from 60 to 385 with a dot at 115.")
def value_to_place(c):
    c.view(0, W, 0, H)
    y1, y2, y3 = 2.62, 1.55, 0.52
    c.path([(P, y1 - 0.02), (P, y3)], color="muted", width=0.8, dash="dashed")
    for i, (y, words) in enumerate(((y1, "on the bird"), (y2, "share of the way"), (y3, "on the paper"))):
        c.circle((0.17, y), 0.135, fill="white", color="ink", width=1.1)
        head(c, 0.17, y, str(i + 1))
        say(c, 0.36, y, words, pos="right")
    # 1: the ruler and the flipper that lies along it
    ruler(c, (L, y1), (R, y1), 0.24, 65, long=5)
    wing = [(0.0, 0.05), (-0.10, 0.02), (-0.50, 0.02), (-1.30, 0.03), (-1.75, 0.05), (-1.80, 0.20), (-1.72, 0.34), (-1.20, 0.33), (-0.60, 0.24), (-0.15, 0.13)]
    pts = put(P, y1, 0.98)(sh.spline(wing, 8, closed=True))
    pts[:, 0] = P - (pts[:, 0].max() - pts[:, 0])
    pts = pts[pts[:, 0] > 1.42]
    c.polygon(pts, fill=tint("ink", 0.15), color="ink", width=0.8)
    c.path([(P - 0.42, y1 + 0.09), (P - 0.62, y1 + 0.13)], color="white", width=0.7)
    code(c, P + 0.05, y1 + 0.24, "181", pos="right")
    code(c, L + 0.02, y1 - 0.38, "170")
    code(c, R, y1 - 0.38, "235")
    say(c, R + 0.24, y1 - 0.38, "mm", pos="right")
    # 2: the bar of the share
    rect(c, L, y2 - 0.12, R, y2 + 0.12)
    rect(c, L, y2 - 0.12, P, y2 + 0.12, fill=tint("series1", 0.55))
    say(c, P + 0.05, y2 + 0.26, "0.169", pos="right")
    code(c, L, y2 - 0.26, "0")
    code(c, R, y2 - 0.26, "1")
    # 3: the axis on the paper
    c.arrow((L, y3), (R + 0.20, y3), width=1.0)
    for v, x in ((60, L), (385, R)):
        c.segment((x, y3 - 0.05), (x, y3 + 0.05), color="ink", width=1.0)
        code(c, x, y3 - 0.20, str(v))
    say(c, R + 0.24, y3 - 0.20, "steps", pos="right")
    mark(c, P, y3, "Adelie", 0.085, width=1.0)
    code(c, P + 0.10, y3 + 0.20, "115", pos="right")
