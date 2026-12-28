"""F12, Chapter 2, fig:f12-02-opening-plate (index.md). A kitchen table on which five things are changing."""

import numpy as np

from _f12_02 import DARK, FAINT, FLESH, GREY, MID, PALE, RIPE, SOFT, apple_half, banana, bottle, box, closed, knife, lemon_half, line, oval, put, w, wedge
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.50
WALL = tint("muted", 0.88)
SKY = tint("muted", 0.97)
WOOD = tint("ink", 0.86)


def teapot(c, x, y):
    line(c, (x - 0.28, y + 0.36), (x - 0.47, y + 0.36), (x - 0.47, y + 0.14), (x - 0.27, y + 0.10), width=3.0)
    c.polygon(sh.tube(sh.spline([(x + 0.24, y + 0.16), (x + 0.40, y + 0.22), (x + 0.46, y + 0.42)], 8), np.linspace(0.13, 0.05, 17)), fill=PALE, color="ink", width=1.0)
    c.polygon(closed((x - 0.18, y), (x + 0.18, y), (x + 0.31, y + 0.20), (x + 0.20, y + 0.42), (x, y + 0.46), (x - 0.20, y + 0.42), (x - 0.31, y + 0.20)), fill=PALE, color="ink", width=1.1)
    line(c, (x - 0.19, y + 0.415), (x, y + 0.385), (x + 0.19, y + 0.415), width=0.8)
    c.circle((x, y + 0.505), 0.04, fill=DARK, color="ink", width=0.6)


def bowl(c, x, y):
    c.polygon([(x - 0.72, y + 0.42)] + list(sh.spline([(x - 0.72, y + 0.42), (x - 0.56, y + 0.12), (x - 0.24, y), (x + 0.24, y), (x + 0.56, y + 0.12), (x + 0.72, y + 0.42)], 8)),
              fill="white", color="ink", width=1.3)
    line(c, (x - 0.62, y + 0.27), (x, y + 0.21), (x + 0.62, y + 0.27), color=GREY, width=1.0)


@figure("f12-02-opening-plate", size=(W, H), aspect="equal",
        alt="A kitchen table under a window. On a board lies half an apple with its cut face to the front, and the face is brownish. Beside it stand a pale wedge of "
            "apple and half a lemon. A knife lies in front of the board. At the left is a bowl with three bananas, one of them with dark spots. On the window sill "
            "a bottle half full of oil stands in the light, next to a small teapot.")
def plate(c):
    c.view(0, W, 0, H)
    c.polygon([(0.02, 1.02), (W - 0.02, 1.02), (W - 0.02, H - 0.02), (0.02, H - 0.02)], fill=WALL, color=None)
    # the window
    x0, x1, y0, y1 = 2.02, 4.98, 1.80, H - 0.10
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=SKY, color="ink", width=1.4)
    for x in ((x0 + x1) / 2,):
        c.path([(x, y0), (x, y1)], color="ink", width=2.6)
    c.path([(x0, 2.86), (x1, 2.86)], color="ink", width=1.6)
    c.polygon([(x0 - 0.14, y0 - 0.12), (x1 + 0.14, y0 - 0.12), (x1 + 0.14, y0), (x0 - 0.14, y0)], fill="white", color="ink", width=1.2)
    bottle(c, put(4.12, y0, 1.18), 1.0, 0.42)
    teapot(c, 2.72, y0)
    # the table
    c.polygon([(0.02, 0.02), (W - 0.02, 0.02), (W - 0.02, 1.30), (0.02, 1.30)], fill=WOOD, color=None)
    c.path([(0.02, 1.30), (W - 0.02, 1.30)], color="ink", width=1.4)
    for y in (0.20, 0.62, 1.10):
        line(c, (0.10, y), (1.8, y + 0.02), (3.6, y - 0.02), (W - 0.10, y), color=tint("ink", 0.72), width=0.6)
    # bananas in the bowl
    banana(c, put(0.62, 1.72, 0.92, 24), RIPE)
    banana(c, put(1.20, 1.72, 0.92, -14), RIPE)
    banana(c, put(0.90, 1.56, 1.10, 4), RIPE, spots=[(0.24, 0.0), (0.31, 0.05), (0.38, -0.01), (0.46, 0.055), (0.52, -0.01), (0.60, 0.05), (0.68, 0.0), (0.76, 0.03)])
    bowl(c, 0.92, 0.94)
    # the board
    c.polygon(box(3.40, 0.86, 1.56, 0.30, 7, 240), fill=PALE, color="ink", width=1.3)
    c.polygon(oval(4.76, 0.86, 0.06, 0.05), fill=WOOD, color="ink", width=0.8)
    apple_half(c, put(2.54, 1.06, 0.98), tint("accent", 0.58), 1.2)
    wedge(c, put(3.46, 0.92, 0.72), FLESH, 1.0)
    lemon_half(c, put(4.22, 1.04, 0.62), 1.0)
    knife(c, put(3.36, 0.30, 1.90, 3), 1.2)
