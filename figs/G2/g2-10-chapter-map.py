"""G2, Chapter 10, fig:g2-10-chapter-map (index.md). Six sections in two rows, with a small picture for each."""

import math

import numpy as np

from _g2_10 import CELL, IND, POL, REP, STRAND, gene, head, inch, polymerase, repressor, say
from bhb.figlib import BACK, figure, tint

W, H = 5.29, 3.12
BW, BH = 1.62, 1.12


def two(c, x, y):
    x0, y0 = x - 0.52, y - 0.27
    c.arrow((x0, y0), (x0 + 1.08, y0), width=0.8)
    c.arrow((x0, y0), (x0, y0 + 0.62), width=0.8)
    c.path([(x0 + 0.06, y0 + 0.06), (x0 + 0.32, y0 + 0.26), (x0 + 0.58, y0 + 0.26), (x0 + 0.86, y0 + 0.48), (x0 + 1.0, y0 + 0.48)], color="series1", width=1.7)


def strands(c, x0, x1, y):
    for k, d in enumerate((0.025, -0.025)):
        c.segment((x0, y + d), (x1, y + d), color=STRAND[k], width=1.4, layer=BACK)


def mutants(c, x, y):
    strands(c, x - 0.6, x + 0.6, y - 0.18)
    gene(c, x + 0.12, x + 0.50, y - 0.18, "", fill=tint("wall", 0.72), h=0.16)
    repressor(c, x - 0.16, y - 0.12, 1.05)


def copies(c, x, y):
    c.rounded_rect(x - 0.62, y - 0.29, x + 0.62, y + 0.34, 0.24, fill=CELL, color="ink", width=1.0, layer=BACK)
    for d in (0.13, -0.10):
        strands(c, x - 0.42, x + 0.42, y + d)
        gene(c, x - 0.02, x + 0.30, y + d, "", fill=tint("wall", 0.72), h=0.13)
        c.rounded_rect(x - 0.24, y + d - 0.05, x - 0.10, y + d + 0.05, 0.02, fill=tint(REP, 0.4), color=REP, width=0.8)


def glucose_vote(c, x, y):
    t = np.linspace(0, 1, 30)
    line = np.stack([x + 0.62 * (2 * t - 1), y + 0.22 - 0.46 * np.sin(math.pi * t) ** 1.4], axis=1)
    for k, d in enumerate((0.025, -0.025)):
        c.path(line + (0, d), color=STRAND[k], width=1.4, layer=BACK)
    pts = [(0, -0.20), (-0.20, -0.12), (-0.25, 0.06), (-0.13, 0.16), (0, 0.07), (0.13, 0.16), (0.25, 0.06), (0.20, -0.12)]
    c.spline([(x + 0.85 * a, y + 0.05 + 0.85 * b) for a, b in pts], closed=True, fill=tint("water", 0.5), color="water", width=1.0)


def much(c, x, y):
    x0, y0 = x - 0.52, y - 0.27
    c.arrow((x0, y0), (x0 + 1.08, y0), width=0.8)
    c.arrow((x0, y0), (x0, y0 + 0.62), width=0.8)
    t = np.linspace(0, 1, 40)
    c.path(np.stack([x0 + 0.98 * t, y0 + 0.47 * (1 - np.exp(-4.2 * t))], axis=1), color="series3", width=1.7)
    c.segment((x0, y0 + 0.48), (x0 + 1.0, y0 + 0.48), color="muted", width=0.7, dash="dashed")


def virus(c, x, y):
    ink = dict(color="ink", width=0.9)
    r = 0.17
    c.path([(x + r * math.sin(math.radians(60 * k)), y + 0.15 + r * math.cos(math.radians(60 * k))) for k in range(6)], closed=True, fill=tint("protein", 0.62), color=POL, width=1.0)
    q = np.linspace(0, 1, 30)
    c.path(np.stack([x + 0.022 * np.sin(q * 20), y - 0.02 - 0.27 * q], axis=1), color=POL, width=1.6)
    for m in (-1, 1):
        c.path([(x, y - 0.29), (x + m * 0.05, y - 0.32)], **ink)


@figure("g2-10-chapter-map", size=(W, H),
        alt="Six numbered boxes in two rows, joined by arrows. First row, the switch: 1 two sugars, with a curve that has a step; 2 mutants, with a repressor on a line; "
            "3 two copies, with two DNA lines in one cell. Second row, more: 4 glucose, with a bent DNA; 5 how much, with a rising curve; 6 a virus, with a phage.")
def chapter_map(c):
    inch(c, W, H)
    stops = [("1  two sugars", two), ("2  mutants", mutants), ("3  two copies", copies), ("4  glucose", glucose_vote), ("5  how much", much), ("6  a virus", virus)]
    xs = [0.02 + BW / 2, W / 2, W - 0.02 - BW / 2]
    ys = [2.28, 0.70]
    head(c, 0.04, H - 0.12, "The switch", pos="right")
    head(c, 0.04, ys[1] + BH / 2 + 0.16, "More about it", pos="right")
    for k, (words, icon) in enumerate(stops):
        x, y = xs[k % 3], ys[k // 3]
        c.rounded_rect(x - BW / 2, y - BH / 2, x + BW / 2, y + BH / 2, 0.08, color="muted", width=0.8, fill="white", layer=BACK)
        icon(c, x, y + 0.15)
        say(c, x, y - 0.41, words)
        if k % 3 < 2:
            c.arrow((x + BW / 2 + 0.01, y), (xs[k % 3 + 1] - BW / 2 - 0.01, y), color="ink", width=1.6)
    xm = xs[2]
    ym = (ys[0] + ys[1]) / 2
    c.path([(xm, ys[0] - BH / 2), (xm, ym + 0.0), (xs[0] + 0.55, ym), (xs[0] + 0.55, ys[1] + BH / 2 + 0.01)], color="ink", width=1.6, arrow="->")
