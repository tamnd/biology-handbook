"""E4, Chapter 1, fig:e4-01-chapter-map (index.md). Order on the left, years on the right, and where they meet."""

import numpy as np

from _e4_01 import ASH, CODE, ERA, GREY, SHALE, comb, lattice, rect, say, w, zircon  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(0.9), 3.5
BW, BH = 1.62, 0.56


def box(c, x, y, wide=BW, high=BH):
    c.rounded_rect(x - wide / 2, y - high / 2, x + wide / 2, y + high / 2, 0.08, color="ink", width=0.9, fill="white")


def stop(c, x, y, n, words, draw, wide=BW):
    box(c, x, y, wide)
    draw(c, x - wide / 2 + 0.32, y)
    say(c, x - wide / 2 + 0.62, y, f"{n}~~{words}", pos="right")


def layers(c, x, y):
    for k in range(4):
        c.polygon(rect(x - 0.2, y - 0.18 + 0.09 * k, x + 0.2, y - 0.09 + 0.09 * k), fill=GREY[k], color="ink", width=0.5)


def fossil(c, x, y):
    comb(c, x, y, 0.4)


def crystal(c, x, y):
    p = zircon(0.42, 0.22, 0.26)
    c.polygon(p + np.array([x, y]), fill=tint("water", 0.75), color="ink", width=0.8)
    c.polygon(0.55 * p + np.array([x, y]), fill="white", color="ink", width=0.5)


def formula(c, x, y):
    t = np.linspace(0, 1, 30)
    c.path([(x - 0.19, y + 0.19), (x - 0.19, y - 0.17), (x + 0.21, y - 0.17)], color="ink", width=0.7)
    c.path(np.stack([x - 0.19 + 0.38 * t, y - 0.15 + 0.32 * np.exp(-2.6 * t)], axis=1), color="accent", width=1.4)


def check(c, x, y):
    for d in (-0.105, 0.105):
        c.circle((x + d, y), 0.095, fill="white", color="ink", width=0.8, n=40)
        c.path([(x + d, y + 0.065), (x + d, y), (x + d + 0.045, y + 0.02)], color="ink", width=0.8)


def ash(c, x, y):
    for a, b, f in ((-0.2, -0.07, SHALE), (-0.07, -0.01, ASH), (-0.01, 0.09, SHALE), (0.09, 0.14, ASH), (0.14, 0.2, SHALE)):
        c.polygon(rect(x - 0.2, y + a, x + 0.2, y + b), fill=f, color="ink", width=0.4)


def strip(c, x, y):
    for a, b, e in ((-0.22, 0.12, "old"), (0.12, 0.17, "paleozoic"), (0.17, 0.2, "mesozoic"), (0.2, 0.22, "cenozoic")):
        c.polygon(rect(x + a, y - 0.07, x + b, y + 0.07), fill=ERA[e], color=None, width=0)
    c.polygon(rect(x - 0.22, y - 0.07, x + 0.22, y + 0.07), fill=None, color="ink", width=0.7)


@figure("e4-01-chapter-map", size=(W, H), aspect="equal",
        alt="Two columns of boxes, order and years, that lead to ash between fossils and to ten metres of paper.")
def chapter_map(c):
    c.view(0, W, 0, H)
    xl, xr, wide = 1.0, W - 1.0, 1.84
    rows = (2.93, 2.18, 1.43)
    say(c, xl, 3.38, "order", color="mutedtext")
    say(c, xr, 3.38, "years", color="mutedtext")
    y1, y2 = 2.7, 1.72
    c.arrow((xl, y1 - BH / 2), (xl, y2 + BH / 2 + 0.02), color="ink", width=1.0)
    c.arrow((xr, rows[0] - BH / 2), (xr, rows[1] + BH / 2 + 0.02), color="ink", width=1.0)
    c.arrow((xr, rows[1] - BH / 2), (xr, rows[2] + BH / 2 + 0.02), color="ink", width=1.0)
    stop(c, xl, y1, 1, "layers", layers, wide)
    stop(c, xl, y2, 2, "fossils", fossil, wide)
    stop(c, xr, rows[0], 3, "crystal", crystal, wide)
    stop(c, xr, rows[1], 4, "formula", formula, wide)
    stop(c, xr, rows[2], 5, "check", check, wide)
    y6, mid, big = 0.34, W / 2, 2.26
    xa, xb = big / 2 + 0.02, W - big / 2 - 0.02
    stop(c, xa, y6, 6, "ash between fossils", ash, big)
    stop(c, xb, y6, 7, "ten metres of paper", strip, big)
    c.arrow((xl - 0.1, y2 - BH / 2), (xl - 0.1, y6 + BH / 2 + 0.02), color="ink", width=1.0)
    yy = 0.89
    c.path([(xr, rows[2] - BH / 2), (xr, yy), (xl + 0.35, yy), (xl + 0.35, y6 + BH / 2 + 0.01)], color="ink", width=1.0, arrow="->")
    c.arrow((xa + big / 2, y6), (xb - big / 2 - 0.01, y6), color="ink", width=1.0)
