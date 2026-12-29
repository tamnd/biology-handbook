"""E4, Chapter 3, fig:e4-03-chapter-map (index.md). The seven teaching sections, each with a small drawing."""

import numpy as np

from _e4_03 import CODE, MAT, SAND_PALE, STONE_PALE, cell_thread, cone_row, dome, rect, say, sign, spring, triangle, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.45
BW, BH = 1.12, 0.78


def mound(c, x, y):
    dome(c, x, y - 0.26, 0.36, 0.5, layers=5, skin=MAT)


def cones(c, x, y):
    cone_row(c, x - 0.46, x + 0.46, y - 0.24, [(x - 0.28, 0.26, 0.14), (x + 0.02, 0.3, 0.15), (x + 0.31, 0.25, 0.14)], layers=4, step=0.05)


def carbon(c, x, y):
    r = np.random.RandomState(3)
    c.circle((x + 0.12, y - 0.02), 0.115, fill="ink", color=None, n=40)
    spots = [(-0.36, 0.18), (-0.18, 0.2), (0.02, 0.22), (0.24, 0.2), (0.4, 0.1), (-0.27, 0.02), (-0.1, 0.05), (0.38, -0.08), (-0.4, -0.13), (-0.17, -0.12), (-0.02, -0.21), (0.16, -0.24), (0.33, -0.23),
             (-0.27, -0.25)]
    for a, b in spots:
        c.circle((x + a + r.uniform(-0.01, 0.01), y + b), 0.052, fill=STONE_PALE, color="ink", width=0.8, n=30)


STOPS = [(0.62, 2.55, mound, ["A mound", "that grows"]), (1.97, 2.55, cones, ["Cones on", "an old shore"]), (3.32, 2.55, lambda c, x, y: spring(c, x, y - 0.14, 0.4), ["A hot", "spring"]),
         (4.67, 2.55, carbon, ["Light", "carbon"]), (1.29, 0.8, lambda c, x, y: cell_thread(c, x, y, 0.84, 0.085, cells=8, turn=0.32), ["Threads", "in chert"]),
         (2.64, 0.8, lambda c, x, y: triangle(c, x, y - 0.24, 0.3, 0.5), ["Wedges", "in Greenland"]), (3.99, 0.8, lambda c, x, y: c.text((x, y), "{\\Huge ?}", color="accent"), ["The", "beginning"])]


@figure("e4-03-chapter-map", size=(W, H), aspect="equal",
        alt="Seven boxes with small pictures: a layered dome, three cones, a pool with steam, one large and many small dots, a chain of cells, a layered triangle, a question mark. A"
            " bracket marks boxes two and three as finds that stand well, another marks boxes five and six as in dispute.")
def chapter_map(c):
    c.view(0, W, 0, H)
    for a, b, y, words, sure in ((1.97, 3.32, 3.08, "stand well", True), (1.29, 2.64, 1.33, "in dispute", False)):
        x0, x1 = a - BW / 2, b + BW / 2
        c.path([(x0, y - 0.06), (x0, y), (x1, y), (x1, y - 0.06)], color="ink", width=0.8)
        m = (x0 + x1) / 2
        sign(c, m - 0.5, y + 0.17, sure)
        say(c, m - 0.36, y + 0.17, words, pos="right")
    for k, (x, y, draw, title) in enumerate(STOPS):
        c.rounded_rect(x - BW / 2, y - BH / 2, x + BW / 2, y + BH / 2, 0.06, fill="white", color="ink", width=0.9)
        draw(c, x, y)
        say(c, x, y - BH / 2 - 0.14, [f"{k + 1}~~{title[0]}", title[1]])
