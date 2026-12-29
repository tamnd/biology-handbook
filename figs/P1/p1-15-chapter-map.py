"""P1, Chapter 15, fig:p1-15-chapter-map (index.md). The way through the chapter: seven numbered sections in three
groups, food, then fibre and wood, then variety."""

import numpy as np

from _p1_15 import head, say, w, GREEN, GREY, STRAW, WALL
from bhb.figlib import tint
from bhb.figlib import figure

W, H = w(1), 2.95

ALT = ("Seven numbered boxes in three groups. Food: 1 a few grasses, 2 three grains, 3 stem or root. Fibre and wood: 4 "
       "a cotton thread, 5 wood. Variety: 6 one kind only, 7 one market. Arrows lead from the first group to the second "
       "and to the third. Each box holds a small picture.")

BW, BH = 0.70, 0.27             # half width and half height of a box


def ic_grasses(c, x, y):
    for u in (-0.05, 0.0, 0.05):
        c.spline([(x + u, y - 0.12), (x + u * 1.6, y + 0.02), (x + u * 2.2, y + 0.12)], color=GREEN, width=1.0, cap="round")


def ic_grains(c, x, y):
    for u in (-0.07, 0.03, -0.02):
        c.circle((x + u, y + (0.06 if u > 0 else -0.05)), 0.045, fill=tint(WALL, 0.5), color="ink", width=0.5)


def ic_tuber(c, x, y):
    t = np.linspace(0, 2 * np.pi, 30)
    c.polygon(np.column_stack([x + 0.11 * np.cos(t), y - 0.03 + 0.08 * np.sin(t)]), fill=tint(WALL, 0.5), color="ink", width=0.6)
    c.spline([(x, y + 0.04), (x - 0.02, y + 0.12)], color=GREEN, width=1.0, cap="round")


def ic_thread(c, x, y):
    xs = np.linspace(x - 0.12, x + 0.12, 30)
    c.spline(np.column_stack([xs, y + 0.07 * np.sin((xs - x) * 28)]), color=tint("ink", 0.5), width=1.0)


def ic_wood(c, x, y):
    c.polygon([(x - 0.12, y - 0.09), (x + 0.12, y - 0.09), (x + 0.12, y + 0.09), (x - 0.12, y + 0.09)],
              fill=tint(WALL, 0.55), color="ink", width=0.6)
    for u in (-0.05, 0.0, 0.05):
        c.segment((x - 0.12, y + u), (x + 0.12, y + u), color=tint(WALL, 0.2), width=0.4)


def ic_onekind(c, x, y):
    for u in (-0.10, -0.03, 0.04, 0.11):
        c.circle((x + u, y), 0.028, fill=GREEN, color=None)


def ic_market(c, x, y):
    c.polygon([(x - 0.12, y - 0.08), (x + 0.12, y - 0.08), (x + 0.12, y + 0.0), (x - 0.12, y + 0.0)],
              fill=tint(WALL, 0.55), color="ink", width=0.5)
    c.polygon([(x - 0.14, y + 0.0), (x + 0.14, y + 0.0), (x + 0.10, y + 0.11), (x - 0.10, y + 0.11)],
              fill=STRAW, color="ink", width=0.5)


def box(c, x, y, num, words, icon):
    c.rounded_rect(x - BW, y - BH, x + BW, y + BH, 0.05, fill=tint("muted", 0.9), color="ink", width=0.9)
    say(c, x - BW + 0.08, y, f"{num}  {words}", pos="right")
    icon(c, x + BW - 0.22, y)


@figure("p1-15-chapter-map", size=(W, H), aspect="equal", alt=ALT)
def chapter_map(c):
    c.view(0, W, 0, H)
    cols = (1.02, 2.72, 4.42)
    head(c, cols[0], H - 0.16, "Food")
    head(c, cols[1], H - 0.16, "Fibre and wood")
    head(c, cols[2], H - 0.16, "Variety")

    box(c, cols[0], 2.18, 1, "a few grasses", ic_grasses)
    box(c, cols[0], 1.52, 2, "three grains", ic_grains)
    box(c, cols[0], 0.86, 3, "stem or root", ic_tuber)
    box(c, cols[1], 1.85, 4, "a cotton thread", ic_thread)
    box(c, cols[1], 1.19, 5, "wood", ic_wood)
    box(c, cols[2], 1.85, 6, "one kind only", ic_onekind)
    box(c, cols[2], 1.19, 7, "one market", ic_market)

    c.arrow((cols[0] + BW + 0.04, 1.52), (cols[1] - BW - 0.04, 1.52), color="ink", width=1.6)
    c.arrow((cols[1] + BW + 0.04, 1.52), (cols[2] - BW - 0.04, 1.52), color="ink", width=1.6)
