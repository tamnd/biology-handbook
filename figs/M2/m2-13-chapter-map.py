"""M2, Chapter 13, fig:m2-13-chapter-map. Six stops, and the place of the chapter on the map of the volume."""

import math

from _m2_13 import N, bar, bend, card, drop, inch, nitro
from _m2_map import coin, metabolic_map
from bhb.figlib import figure, tint

W, H = 1.62, 1.12


def wastes(c, x, y):
    nitro(c, (x - 0.52, y))
    c.segment((x - 0.16, y), (x + 0.06, y), width=1.0, layer=2)
    nitro(c, (x - 0.16, y))
    nitro(c, (x + 0.06, y))
    pts = [(x + 0.42, y + 0.11), (x + 0.64, y + 0.11), (x + 0.64, y - 0.11), (x + 0.42, y - 0.11)]
    c.path(pts, closed=True, width=1.0, layer=2)
    for p in pts:
        nitro(c, p)


def hands(c, x, y):
    bar(c, x - 0.52, y - 0.17, 3)
    bar(c, x + 0.16, y - 0.17, 4)
    nitro(c, (x - 0.38, y + 0.08))
    bend(c, (x - 0.25, y + 0.12), (x + 0.3, y - 0.04), 0.13, width=1.2)


def carriers(c, x, y):
    c.path([(x - 0.7, y - 0.18), (x + 0.68, y - 0.18), (x + 0.68, y + 0.18), (x - 0.7, y + 0.18)], closed=True, color=None, fill=tint("membrane", 0.82), layer=0)
    for s in (-1, 1):
        c.segment((x - 0.7, y + 0.18 * s), (x + 0.68, y + 0.18 * s), color="membrane", width=1.3)
    bar(c, x - 0.5, y, 5, 2)
    c.arrow((x + 0.4, y), (x + 0.64, y), width=1.2)


def ring(c, x, y):
    r = 0.24
    for k in range(5):
        a = 90 - 72 * k
        t = [math.radians(a - 14 - (72 - 28) * i / 10) for i in range(11)]
        c.path([(x + r * math.cos(u), y + r * math.sin(u)) for u in t], arrow="->", width=1.1)
        u = math.radians(a)
        c.circle((x + r * math.cos(u), y + r * math.sin(u)), 0.035, n=20, fill="ink", width=0.3)


def price(c, x, y):
    coin(c, (x - 0.26, y), r=0.15, word=None)
    drop(c, x + 0.26, y - 0.07, 0.125)


def scales(c, x, y):
    c.segment((x, y - 0.24), (x, y + 0.2), width=1.2)
    c.segment((x - 0.14, y - 0.24), (x + 0.14, y - 0.24), width=1.4)
    c.segment((x - 0.42, y + 0.2), (x + 0.42, y + 0.2), width=1.2)
    for s in (-1, 1):
        for d in (-0.16, 0.16):
            c.segment((x + 0.42 * s, y + 0.2), (x + 0.42 * s + d, y - 0.08), width=0.7)
        c.path([(x + 0.42 * s - 0.18, y - 0.08), (x + 0.42 * s + 0.18, y - 0.08), (x + 0.42 * s + 0.08, y - 0.15), (x + 0.42 * s - 0.08, y - 0.15)],
               closed=True, fill="#D5D9DF", width=0.9)
        nitro(c, (x + 0.42 * s, y - 0.0), r=0.075)


STOPS = [("1", "three wastes", wastes), ("2", "a group changes hands", hands), ("3", "carriers in the blood", carriers),
         ("4", "a cycle", ring), ("5", "the price", price), ("6", "a balance", scales)]


@figure(
    "m2-13-chapter-map",
    size=(5.3, 3.5),
    alt=(
        "Six numbered boxes joined by arrows: 1 three wastes, 2 a group changes hands, 3 carriers in the blood, 4 a"
        " cycle, 5 the price, 6 a balance. Below, the small map of metabolism with the lines from protein to urea in"
        " colour."
    ))
def chapter_map(c):
    inch(c)
    for k, (n, words, icon) in enumerate(STOPS):
        x, y = 1.83 * (k % 3), -1.38 * (k // 3)
        card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
        c.text((x - W / 2 + 0.12, y + H / 2 - 0.13), r"\textbf{" + n + "}")
        icon(c, x, y + 0.06)
        c.text((x, y - H / 2 + 0.14), words)
        if k % 3 < 2:
            c.arrow((x + W / 2 + 0.02, y), (x + 1.83 - W / 2 - 0.02, y), color="muted", width=1.2)
    y = -H / 2 - 0.13
    c.path([(3.66, -H / 2 - 0.02), (3.66, y), (0, y), (0, -1.38 + H / 2 + 0.02)], color="muted", width=1.2, arrow="->")
    metabolic_map(c, lit=13, at=(-0.78, -2.98), width=1.32, tone=N)
    c.text((0.72, -2.5), "in colour: from protein to urea", pos="right")
