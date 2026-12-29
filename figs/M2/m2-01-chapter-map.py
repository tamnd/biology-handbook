"""M2, Chapter 1, fig:m2-01-chapter-map. Six stops."""

import numpy as np
from _m2_01 import carbon, card, inch, pool
from _m2_map import coin, hexa, metabolic_map, square
from bhb.figlib import figure

W, H = 1.62, 1.3


def poster(c, x, y):
    metabolic_map(c, lit=None, at=(x - 0.6, y - 0.4), width=1.2)


def hub(c, x, y):
    for k in range(8):
        a = np.radians(45 * k + 12)
        d = np.array([1.25 * np.cos(a), np.sin(a)])
        c.segment(np.array([x, y]) + 0.09 * d, np.array([x, y]) + 0.36 * d, width=0.9)
        c.circle(np.array([x, y]) + 0.38 * d, 0.03, n=16, fill="ink", width=0.3)
    c.circle((x, y), 0.1, n=32, fill="accent", color="accent", width=0.8)


def funnels(c, x, y):
    for s, dash in ((-1, "solid"), (1, "densely dashed")):
        for dy in (0.3, 0.0, -0.3):
            p, q = (x + s * 0.56, y + dy), (x + s * 0.12, y + 0.18 * dy)
            c.path([p, q] if s < 0 else [q, p], width=1.1, dash=dash, arrow="->")
    c.circle((x, y), 0.075, n=32, fill="accent", color="accent", width=0.8)


def small(c, x, y):
    coin(c, (x - 0.42, y), r=0.14, word=None)
    square(c, (x, y), r=0.12, word=None)
    hexa(c, (x + 0.42, y), r=0.15, word=None)


def basin(c, x, y):
    top = pool(c, x, y - 0.32, 0.6, 0.5, 0.6)
    c.arrow((x - 0.62, y + 0.32), (x - 0.18, top + 0.06), color="water", width=1.4)
    c.arrow((x + 0.32, y - 0.24), (x + 0.64, y - 0.24), color="water", width=1.4)


def heavy(c, x, y):
    for k, hot in enumerate((True, False, False, True, False)):
        p = (x - 0.48 + 0.24 * k, y + 0.05 * (-1) ** k)
        if k:
            c.segment((p[0] - 0.24, y - 0.05 * (-1) ** k), p, width=1.0, layer=2)
        carbon(c, p, "", hot, 0.075)


STOPS = [("1", "a full poster", poster), ("2", "a few crossroads", hub), ("3", "break and build", funnels),
         ("4", "small carriers", small), ("5", "a pool that flows", basin), ("6", "marked atoms", heavy)]


@figure(
    "m2-01-chapter-map",
    size=(5.3, 3.05),
    alt=(
        "Six numbered boxes in two rows. 1, a full poster: a small grey map. 2, a few crossroads: a large dot with eight ways."
        " 3, break and build: three arrows run into a dot and three dashed arrows run out. 4, small carriers: a disc with three"
        " dots, a full square and a hexagon with S. 5, a pool that flows: a basin with an arrow in and an arrow out. 6, marked"
        " atoms: a chain of five discs, two of them full. Arrows join the boxes in this order."
    ))
def chapter_map(c):
    inch(c)
    for k, (n, words, icon) in enumerate(STOPS):
        x, y = 1.83 * (k % 3), -1.6 * (k // 3)
        card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
        c.text((x - W / 2 + 0.12, y + H / 2 - 0.13), r"\textbf{" + n + "}")
        icon(c, x + 0.03, y + 0.1)
        c.text((x, y - H / 2 + 0.14), words)
        if k % 3 < 2:
            c.arrow((x + W / 2 + 0.02, y), (x + 1.83 - W / 2 - 0.02, y), color="muted", width=1.2)
    y = -H / 2 - 0.15
    c.path([(3.66, -H / 2 - 0.02), (3.66, y), (0, y), (0, -1.6 + H / 2 + 0.02)], color="muted", width=1.2, arrow="->")
