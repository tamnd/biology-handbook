"""P1, Chapter 5, fig:p1-05-patch (section 2). Barley roots in three layers of sand, after the trial of Drew (1975). A sketch, not a count."""

import numpy as np

from _p1_05 import FAINT, STEM, head, line, w
from bhb.figlib import figure, tint

W, H = w(1), 2.95
PW, PH = 2.60, 2.62
X0, X1 = 0.62, 2.56
EDGES = (2.02, 1.38, 0.74, 0.06)


def seedling(c, rich):
    for k in range(3):
        c.polygon([(X0, EDGES[k + 1]), (X1, EDGES[k + 1]), (X1, EDGES[k]), (X0, EDGES[k])], fill=tint("series1", 0.72) if (k == 1 or not rich) else FAINT, color="ink", width=0.7)
        head(c, X0 - 0.12, (EDGES[k] + EDGES[k + 1]) / 2, str(k + 1))
    m = (X0 + X1) / 2
    y = EDGES[0]
    rs = np.random.RandomState(6)
    for d in (-0.62, 0.0, 0.62):
        p = lambda u, d=d: np.array([m + d * min(1, 1.7 * u) ** 0.8 + 0.012 * np.sin(17 * u + 5 * d), y - u * 1.86])
        for u in np.arange(0.06, 0.95, 0.018 if rich else 0.030):
            q = p(u)
            mid = EDGES[2] < q[1] < EDGES[1]
            if rich and not mid and rs.rand() > 0.28:
                continue
            s = (0.15 if not rich else (0.255 if mid else 0.06)) * (0.8 + 0.3 * rs.rand())
            g = 1 if rs.rand() > 0.5 else -1
            e = q + (g * s, -0.30 * s)
            if e[0] < X0 + 0.02 or e[0] > X1 - 0.02:
                e = q + (-g * s, -0.30 * s)
            line(c, q, (q + e) / 2 + (0, 0.02), e, color="ink", width=0.6)
        line(c, *[p(u) for u in np.linspace(0, 1, 12)], color="ink", width=1.7)
    for a, b in ((-0.22, 0.42), (0.10, 0.52), (0.30, 0.36)):
        line(c, (m, y), (m + 0.3 * a, y + 0.6 * b), (m + a, y + b), color=STEM, width=2.4)


@figure("p1-05-patch", size=(W, H), aspect="equal", panels=2, cols=2,
        alt="Two barley seedlings, each with three main roots through three layers of sand marked 1, 2 and 3. On the left all layers are fed alike, and short side roots stand evenly "
            "along the roots. On the right only layer 2 is rich in nitrate. There the side roots are long and dense, and above and below they are few and short. The main roots are "
            "equally long in both.")
def patch(a, b):
    for c, rich in ((a, False), (b, True)):
        c.view(0, PW, 0, PH)
        seedling(c, rich)
    a.caption = "all layers rich"
    b.caption = "only layer 2 rich"
