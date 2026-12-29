"""E4, Chapter 11, fig:e4-11-coal-strip (02-why-the-swamps-became-coal.md). From a swamp to a seam of coal in four steps.

The steps follow the account of basins that sink in Nelsen and co-workers (2016). Thickness and time are not to scale."""

import numpy as np

from _e4_11 import BARK, CLEAR, CODE, COAL, DARKWATER, MUD, PEAT, SAND, club_moss, lead, oval, say, tree_fern, w, young_pole  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.45
PANELS = 4           # one panel for each step of mech:e4-11-coal
WIDE, TALL = 2.45, 1.4


@figure("e4-11-coal-strip", size=(W, H), aspect="equal",
        alt="Four pictures of the same piece of ground, cut open. In picture a trees stand in shallow water and a trunk lies in it. In picture b a thick brown layer of peat lies under the"
            " trees. In picture c the ground has sunk, and mud and sand lie on the peat under open water. In picture d many layers of rock lie above, and the peat is a thin black band of"
            " coal.")
def strip(c):
    c.view(0, W, 0, H)
    r = sh.rng("coal")
    prev = [0]

    def layer(x, y, lo, hi, fill, key, edge=0.8, last=False):       # the lower edge is the top of the layer drawn before it
        u = np.linspace(0, WIDE, 30)
        q = 0.012 * np.sin(2.1 * u + key + 1.3) + 0.008 * np.sin(5 * u + 2 * key + 2)
        low = 0 * u if last else prev[0]
        prev[0] = hi - 0.006 + q
        top = np.stack([x + u, y + hi + q], axis=1)
        c.polygon(np.concatenate([np.stack([x + u, y + low], axis=1), top[::-1]]), fill=fill, color=None)
        c.path(top, color="ink", width=edge)

    def frame(x, y):
        c.path([(x, y), (x + WIDE, y), (x + WIDE, y + TALL), (x, y + TALL)], color="ink", width=0.7, closed=True)

    def bits(x, y, lo, hi, n):
        for _ in range(n):
            u, v, a = r.uniform(0.12, WIDE - 0.12), r.uniform(lo + 0.03, hi - 0.03), r.uniform(-14, 14)
            c.polygon(sh.place(sh.capsule(r.uniform(0.06, 0.2), 0.022), (x + u, y + v), a, 1.0, False), fill=tint("ink", 0.35), color=None)

    def trees(x, y, g):
        club_moss(c, x + 0.45, y + g, 0.88, 0.05, share=0.72, depth=2, width=0.5, marks=False, leaf=0.05, grain=0.006)
        young_pole(c, x + 0.95, y + g, 0.6, 0.045, tuft_long=0.2)
        club_moss(c, x + 1.5, y + g, 0.8, 0.05, share=0.7, depth=2, width=0.5, marks=False, leaf=0.05, grain=0.006)
        tree_fern(c, x + 2.1, y + g, 0.48, 0.05, leaf=0.24, width=0.5, n=7)

    xa, xb, up, down = 0.05, 2.79, 1.98, 0.22
    # (a) drown
    x, y = xa, up
    layer(x, y, 0, 0.36, MUD, 1, last=True)
    trees(x, y, 0.4)
    layer(x, y, 0.36, 0.45, DARKWATER, 2, edge=0.5)
    c.polygon(sh.tube(np.array([(x + 0.62, y + 0.44), (x + 1.36, y + 0.42)]), 0.06), fill=BARK, color="ink", width=0.6)
    # (b) pile up
    x, y = xb, up
    layer(x, y, 0, 0.14, MUD, 1, last=True)
    layer(x, y, 0.14, 0.44, PEAT, 3)
    bits(x, y, 0.15, 0.42, 26)
    trees(x, y, 0.465)
    layer(x, y, 0.43, 0.52, DARKWATER, 2, edge=0.5)
    # (c) sink
    x, y = xa, down
    layer(x, y, 0, 0.1, MUD, 1, last=True)
    layer(x, y, 0.1, 0.36, PEAT, 3)
    bits(x, y, 0.11, 0.34, 20)
    layer(x, y, 0.36, 0.56, tint("muted", 0.6), 4)
    layer(x, y, 0.56, 0.78, SAND, 5)
    layer(x, y, 0.78, 1.18, CLEAR, 2, edge=0.7)
    for u in (0.35, 0.9, 1.5, 2.1):
        c.arrow((x + u, y + 1.02), (x + u, y + 0.84), color="muted", width=1.0)
    # (d) press and warm
    x, y = xb, down
    layer(x, y, 0, 0.1, MUD, 1, last=True)
    layer(x, y, 0.1, 0.17, COAL, 3)
    for k, (lo, hi, fill) in enumerate(((0.17, 0.32, tint("muted", 0.5)), (0.32, 0.5, SAND), (0.5, 0.68, tint("muted", 0.6)), (0.68, 0.82, tint("rna", 0.75)), (0.82, 1.0, SAND), (1.0, 1.16, tint("muted", 0.72)))):
        layer(x, y, lo, hi, fill, 4 + k)
    for u in (0.5, 1.95):
        c.arrow((x + u, y + 1.36), (x + u, y + 1.2), color="accent", width=1.6)
    for x, y in ((xa, up), (xb, up), (xa, down), (xb, down)):
        frame(x, y)
    # words
    for x, y, t in ((xa, up, "(a)~drown"), (xb, up, "(b)~pile up"), (xa, down, "(c)~sink"), (xb, down, "(d)~press and warm")):
        say(c, x, y - 0.11, t, pos="right")
    say(c, xa + 2.43, up - 0.11, "water, plants", pos="left", color="mutedtext")
    say(c, xb + 2.43, up - 0.11, "peat", pos="left", color="mutedtext")
    say(c, xa + 2.43, down - 0.11, "mud and sand", pos="left", color="mutedtext")
    say(c, xb + 2.43, down - 0.11, "coal", pos="left", color="mutedtext")
