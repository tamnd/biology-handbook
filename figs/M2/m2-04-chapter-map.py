"""M2, Chapter 4, fig:m2-04-chapter-map. The place of the chapter on the map, and its way in six stops."""

import numpy as np
from _m2_04 import MARK, Part, coin, inch, metabolic_map, tint
from bhb.figlib import figure

R, PITCH, X0 = 0.27, 0.645, 1.92


def discs(p, xs, y=0.0, r=0.045, gap=None):
    p.path([(xs[0], y), (xs[-1], y)], color="ink", width=0.8) if gap is None else None
    for x in xs:
        p.circle((x, y), r, fill="white", color="ink", width=0.8, layer=MARK)


def ladder(p):
    for x in (-0.07, 0.07):
        p.path([(x, -0.215), (x, 0.215)], color="ink", width=1.0)
    for k in range(10):
        p.path([(-0.07, -0.18 + 0.04 * k), (0.07, -0.18 + 0.04 * k)], color="ink", width=0.8)


def pay(p):
    ring = [(0.10 + 0.085 * np.cos(np.radians(60 * k)), 0.085 * np.sin(np.radians(60 * k))) for k in range(6)]
    p.path(ring, closed=True, color="ink", width=1.0, fill="white")
    coin(p, (-0.14, 0), 3, r=0.072, word=None)
    p.arrow((-0.06, 0), (0.01, 0), color="ink", width=0.8)


def cut(p):
    for s in (-1, 1):
        xs = [s * (0.055 + 0.07 * k) for k in range(3)]
        discs(p, xs, r=0.034)
    p.path([(0, -0.14), (0, 0.14)], color="accent", width=1.0, dash="dashed")


def earn(p):
    discs(p, (-0.17, -0.09, -0.01), -0.06)
    coin(p, (0.13, 0.08), 3, r=0.072, word=None)
    p.spline([(-0.10, 0.01), (-0.05, 0.08), (0.04, 0.09)], color="ink", width=0.8, arrow="->")


def books(p):
    for v in (-0.055, 0.055):
        p.path([(-0.165, v), (0.165, v)], color="muted", width=0.6)
        p.path([(v, -0.165), (v, 0.165)], color="muted", width=0.6)
    for (i, j), plus in {(-1, 1): 0, (-1, 0): 1, (0, 0): 0, (0, -1): 1, (1, -1): 0, (1, 1): 1}.items():
        x, y = 0.11 * i, 0.11 * j
        p.path([(x - 0.03, y), (x + 0.03, y)], color="ink", width=1.0)
        if plus:
            p.path([(x, y - 0.03), (x, y + 0.03)], color="ink", width=1.0)


def pace(p):
    p.path([(-0.2, 0.13), (-0.10, 0.13), (-0.10, 0.10), (0.0, 0.10), (0.0, -0.09), (0.10, -0.09), (0.10, -0.12), (0.2, -0.12)],
           color="ink", width=1.4)


@figure("m2-04-chapter-map", size=(5.35, 1.12), alt="The small map of metabolism with glycolysis in colour, and six round"
        " pictures with arrows: Ten steps, Pay, Cut, Earn, Books, Pace.")
def draw(c):
    inch(c)
    metabolic_map(c, lit=4, at=(0, -0.50), width=1.42, tone="accent")
    stops = (("Ten steps", ladder), ("Pay", pay), ("Cut", cut), ("Earn", earn), ("Books", books), ("Pace", pace))
    for k, (name, icon) in enumerate(stops):
        x = X0 + k * PITCH
        c.circle((x, 0.08), R, color="ink", width=1.0, fill=tint("ink", 0.97))
        icon(Part(c, (x, 0.08)))
        c.text((x, -0.25), name, pos="below", size="small", gap=0)
        if k:
            c.arrow((x - PITCH + R + 0.02, 0.08), (x - R - 0.02, 0.08), color="muted", width=0.9)
