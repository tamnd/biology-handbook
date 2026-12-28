"""L5, Chapter 16, fig:l5-16-opening-plate (index.md). A yellow-eyed penguin on its nest and a person who stands still two
metres away, after the test of Ellenberg, Mattern and Seddon (2013). Person, penguin and distance are at one scale."""

import numpy as np

from _l5_16 import FAINT, GREEN, PALE, SOIL, WOOD, lines, oval, penguin, person, tuft, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.1
M = 1.18          # inches of paper for one metre


@figure("l5-16-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing of a forest edge near a coast. On the right a penguin lies on a nest of twigs under a bush, with its head up."
            " On the left a person stands still and looks at it through binoculars. A bar between them reads 2 metres. Above the"
            " person: nobody moves. Above the penguin, in red, a pulse line with close beats and the words: and the heart?")
def plate(c):
    c.view(0, W, 0, H)
    g = 0.48
    # the sea and the slope behind
    c.polygon([(0, 1.62), (W, 1.62), (W, 1.75), (0, 1.75)], fill=tint("water", 0.75), color=None)
    c.polygon(np.vstack([[(0, g)], sh.spline([(0, 1.46), (1.2, 1.66), (2.6, 1.48), (4.0, 1.6), (W, 1.78)], 10), [(W, g)]]), fill=FAINT, color=None)
    c.polygon([(0, 0), (W, 0), (W, g), (0, g)], fill=tint(WOOD, 0.80), color=None)
    c.segment((0, g), (W, g), color="ink", width=0.9)
    # the bush over the nest
    rs = sh.rng("l5-16", "bush")
    c.path(sh.spline([(4.98, g), (4.92, 0.95), (4.62, 1.5)], 8), color=WOOD, width=3.2)
    c.path(sh.spline([(4.95, 0.8), (5.0, 1.3), (5.1, 1.7)], 8), color=WOOD, width=2.2)
    crown = sh.union([oval(4.25, 1.62, 0.42, 0.24), oval(4.72, 1.78, 0.5, 0.33), oval(5.1, 1.55, 0.32, 0.36)], 0.02, 1.5, step=0.05)
    crown = crown + rs.normal(0, 0.012, crown.shape)
    crown[:, 0] = np.minimum(crown[:, 0], W)
    c.polygon(crown, fill=tint(GREEN, 0.25), color="ink", width=0.8)
    for _ in range(170):
        x, y = rs.uniform(3.8, 5.2), rs.uniform(1.2, 2.15)
        leaf = sh.place(sh.spline([(-0.06, 0), (0, 0.022), (0.06, 0), (0, -0.022)], 4, closed=True), (x, y), rs.uniform(0, 180))
        if sh.inside(crown, leaf).all():
            c.polygon(leaf, fill=tint(GREEN, float(rs.uniform(0.0, 0.5))), color=None)
    # the nest and the bird
    x = 4.12
    for k in range(60):
        a = rs.uniform(-0.52, 0.52)
        y = g + 0.10 * (1 - (a / 0.55) ** 2) * rs.uniform(0.1, 1.0)
        t = np.radians(rs.uniform(-25, 25))
        d = 0.10 * np.array([np.cos(t), np.sin(t)])
        c.segment((x + a - d[0], y - d[1]), (x + a + d[0], y + d[1]), color=tint(WOOD, float(rs.uniform(0, 0.4))), width=1.0)
    penguin(c, x, g + 0.05, M)
    for k, (tx, h) in enumerate(((2.05, 0.2), (2.6, 0.16), (3.05, 0.24), (0.28, 0.25), (1.62, 0.15))):
        tuft(c, tx, g, h, key=f"plate{k}")
    # the person, 1.7 m
    px = 1.02
    person(c, px, g, 1.7 * M, pose="look")
    # two metres
    left, right = px + 0.17, px + 0.17 + 2 * M
    c.path([(left, 0.26), (right, 0.26)], color="ink", width=1.0)
    for q in (left, right):
        c.segment((q, 0.19), (q, 0.33), color="ink", width=1.0)
    c.polygon([((left + right) / 2 - 0.24, 0.16), ((left + right) / 2 + 0.24, 0.16), ((left + right) / 2 + 0.24, 0.36), ((left + right) / 2 - 0.24, 0.36)], fill=tint(WOOD, 0.80), color=None)
    c.text(((left + right) / 2, 0.26), r"\strut 2 m")
    c.text((1.05, 2.86), r"\strut nobody moves", color="mutedtext")
    # the pulse
    beat = [(0, 0), (0.05, 0), (0.07, 0.04), (0.09, 0), (0.105, -0.05), (0.13, 0.27), (0.155, -0.09), (0.175, 0), (0.20, 0.05), (0.23, 0)]
    pts = [(3.05 + 0.25 * k + a, 2.42 + b) for k in range(8) for a, b in beat]
    c.path(pts, color="accent", width=1.3)
    c.text((4.05, 2.86), r"\strut and the heart?", color="accent")
