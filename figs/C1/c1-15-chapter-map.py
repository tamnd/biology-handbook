"""C1, Chapter 15, fig:chapter-map. The path of the chapter: death on purpose, the body keeps the count, how a cell
takes itself apart, and then a heavy crossing arrow to cells that do not stop. Death across the scales hangs below.
No scale."""

import numpy as np

from bhb.figlib import figure, tint
from bhb.figlib import bio

from _c1_15 import CODE, CYTO, KEY, MEMBRANE, parcels  # noqa: F401

HW, HH = 1.75, 0.9


def box(c, at, num, lines, icon):
    """A rounded box of the path with its section number, its title over one or two lines, and a small icon."""
    x, y = at
    c.rounded_rect(x - HW, y - HH, x + HW, y + HH, 0.28, color="ink", width=1.0, fill=tint(CYTO, 0.9))
    c.circle((x - HW + 0.32, y + HH - 0.32), 0.26, color="ink", width=0.8, fill="white")
    c.label((x - HW + 0.32, y + HH - 0.32), str(num), pos="center", size="footnotesize")
    for i, line in enumerate(lines):
        c.text((x + 0.15, y + 0.28 - 0.42 * i), line, pos="center", size="footnotesize")
    icon(c, (x + 0.1, y - HH + 0.42))


def link(c, a, b, heavy=False):
    """An arrow from the edge of box a toward box b. A heavy crossing arrow is drawn in the accent colour."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    d = (b - a) / np.hypot(*(b - a))
    c.path([a + d * np.array([HW, HH]) * 0.95, b - d * np.array([HW, HH]) * 1.08],
           color=KEY if heavy else "muted", width=1.8 if heavy else 1.0, arrow="->")


def ic_hand(c, p):
    px, py = p
    c.rounded_rect(px - 0.2, py - 0.2, px + 0.2, py + 0.04, 0.06, color="ink", width=0.6, fill=tint(CYTO, 0.7))
    for dx in (-0.14, -0.05, 0.05, 0.14):
        c.segment((px + dx, py + 0.04), (px + dx, py + 0.28), color="ink", width=1.0)


def ic_balance(c, p):
    px, py = p
    c.polygon([(px - 0.1, py - 0.2), (px + 0.1, py - 0.2), (px, py - 0.02)], fill="white", color="ink", width=0.6)
    c.segment((px - 0.3, py + 0.06), (px + 0.3, py + 0.06), color="ink", width=1.0)
    c.segment((px, py - 0.02), (px, py + 0.06), color="ink", width=0.8)


def ic_parcels(c, p):
    parcels(c, p, 0.28, n=4, nucleus=False)


def ic_clump(c, p):
    px, py = p
    for dx, dy in [(-0.13, 0), (0.13, 0), (0, 0.15), (0, -0.15)]:
        c.circle((px + dx, py + dy), 0.11, color=MEMBRANE, width=0.6, fill=tint(CYTO, 0.7))
    c.point(p, color=KEY, r=1.4)


def ic_leaf(c, p):
    px, py = p
    c.spline([(px - 0.28, py), (px, py + 0.2), (px + 0.28, py), (px, py - 0.2)], color="ink", width=0.7,
             closed=True, fill=tint(CYTO, 0.6))
    c.segment((px - 0.24, py - 0.03), (px + 0.24, py + 0.03), color="ink", width=0.5)


STOPS = {
    "purpose": ((0, 0), 1, ["Death on", "purpose"], ic_hand),
    "count": ((4.3, 0), 2, ["The body", "keeps count"], ic_balance),
    "apart": ((8.6, 0), 3, ["A cell takes", "itself apart"], ic_parcels),
    "nonstop": ((12.9, 0), 4, ["Cells that", "do not stop"], ic_clump),
    "scales": ((8.6, -3.4), 5, ["Death across", "the scales"], ic_leaf),
}


@figure("c1-15-chapter-map", size=(4.8, 2.6), aspect="auto",
        alt="A path with four stops. Death on purpose leads to the body keeps the count, which leads to how a cell "
            "takes itself apart. A heavy arrow then crosses to cells that do not stop. A box for death across the "
            "scales hangs below the path. Each stop has a small icon: a hand, a balance, parcels, a clump, a leaf.")
def chapter_map(c):
    for a, b in [("purpose", "count"), ("count", "apart"), ("apart", "scales")]:
        link(c, STOPS[a][0], STOPS[b][0])
    link(c, STOPS["apart"][0], STOPS["nonstop"][0], heavy=True)
    for at, num, lines, icon in STOPS.values():
        box(c, at, num, lines, icon)
