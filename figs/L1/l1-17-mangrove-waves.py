"""L1, Chapter 17, fig:l1-17-mangrove-waves. Waves over bare mud and through a mangrove: a drawing of the shore, and the
mean heights at three gauges in Zhanjiang Bay (Wei and co-workers, 2025) with the model H = H0 exp(-k x)."""

import math

from _l1_17 import CODE, DAY, SOIL, WATER, box, frame, mangrove, w, words
from bhb.figlib import figure

W, H = w(1), 3.55
DOTS = [(-80, 15.6), (0, 14.9), (80, 5.6)]
K = math.log(14.9 / 5.6) / 80
BOX = (0.50, 0.55, 5.00, 1.82)
LEFT, RIGHT = -90, 135


def model(x):
    return 14.9 * math.exp(-K * x)


@figure("l1-17-mangrove-waves", size=(W, H), aspect="equal",
        alt="Above, waves come over bare mud, enter low mangroves with breathing roots and get lower. Below, wave height against distance: dots at 15.6 cm for minus 80 m, 14.9 for 0 and 5.6 for 80,"
            " and a curve that falls through 9.1 at 40 and 5.6 at 80 and goes on dashed to 3.4 at 120.")
def mangrove_waves(c):
    c.view(0, W, 0, H)
    f = frame(c, (LEFT, RIGHT), (0, 18), "distance from the edge of the trees, m", "wave height, cm", xticks=(-80, -40, 0, 40, 80, 120), yticks=(0, 5, 10, 15), at=BOX, over=(0.02, 0.05))
    # the shore: one x for the drawing and the graph
    x0, x1, edge = f(LEFT, 0)[0], f(RIGHT, 0)[0], f(0, 0)[0]
    base, level = 2.26, 2.62
    box(c, x0, x1, base, 3.50, DAY, edge=None)
    n = 300
    xs = [LEFT + (RIGHT - LEFT) * k / n for k in range(n + 1)]
    top = [(f(x, 0)[0], level + 0.0068 * (model(x) if x > 0 else 15.2) * math.sin(2 * math.pi * x / 17)) for x in xs]
    c.polygon([(x0, base)] + top + [(x1, base)], fill=WATER, color=None)
    def mud(px):
        return base + 0.10 + 0.17 * (px - x0) / (x1 - x0)
    for k, m in enumerate((16, 49, 82, 115)):
        px = f(m, 0)[0]
        mangrove(c, px, mud(px) - 0.01, (0.40, 0.43, 0.41, 0.40)[k], pencils=(-0.75, 0.62, 0.86), width=0.6)
    c.polygon([(x0, base), (x1, base), (x1, mud(x1)), (x0, mud(x0))], fill=SOIL, color="ink", width=0.7)
    c.path(top, color="water", width=1.3)
    words(c, (x0 + edge) / 2, 3.36, "bare mud")
    c.segment((edge, base), (edge, 3.50), color="ink", width=0.6, dash="dashed")
    words(c, (edge + x1) / 2, 3.36, "mangrove")
    # the graph
    c.path([f(*DOTS[0]), f(*DOTS[1])], color="muted", width=0.9)
    c.path(f.fn(model, 0, 80), color="accent", width=1.5)
    c.path(f.fn(model, 80, 120), color="accent", width=1.5, dash="dashed")
    for x, h in DOTS:
        c.point(f(x, h), r=2.4)
    for x in (40, 120):
        c.point(f(x, model(x)), r=2.2, hollow=True)
    for x, h, dx, dy in ((-80, 15.6, 0.02, -0.15), (0, 14.9, 0.20, 0.08), (40, 9.1, 0.18, 0.09), (80, 5.6, 0.17, 0.10), (120, 3.4, 0.08, 0.15)):
        p = f(x, h)
        words(c, p[0] + dx, p[1] + dy, f"{h}")
