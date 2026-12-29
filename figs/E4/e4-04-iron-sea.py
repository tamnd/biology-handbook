"""E4, Chapter 4, fig:e4-04-iron-sea (03-the-iron-in-old-seas.md). A wall of banded iron, and two ways to make rust in an old sea.

(a) after the beat of about 85 cm that Lantink and co-workers (2022) give for the rocks at Joffre Falls; the shape of the wall is invented.
(b) the two ways after Cloud (1973) and Kappler and co-workers (2005); not to scale."""

import numpy as np

from _e4_04 import CODE, GAS, ROCK, ROCK_DARK, RUST, curve, oval, pair, person, rect, say, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.35
M = 0.565               # inches for one metre in (a)
FOOT = 0.36


def wall(c):
    x0, x1, beat = 0.04, 1.6, 0.85 * M
    rng = sh.rng("e4-04-wall", 3)
    for k in range(6):
        y = FOOT + k * beat
        soft, top = 0.42 * beat, min(y + beat, H - 0.06)
        c.polygon(rect(x0, y, x1 - 0.08 - 0.03 * rng.rand(), min(y + soft, top)), fill=tint("muted", 0.6), color="ink", width=0.5)
        if y + soft < top:
            edge = x1 - 0.02 * rng.rand()
            c.polygon(rect(x0, y + soft, edge, top), fill=RUST, color="ink", width=0.8)
            n = 6
            for j in range(1, n):
                z = y + soft + (beat - soft) * j / n
                if z < top - 0.01:
                    c.segment((x0, z), (edge, z), color="ink" if j % 2 else "white", width=0.35)
    person(c, 0.62, FOOT, 1.7 * M)
    for k in (3, 4):
        c.segment((1.62, FOOT + k * beat), (1.76, FOOT + k * beat), color="ink", width=0.8)
    c.arrow((1.71, FOOT + 3 * beat + 0.01), (1.71, FOOT + 4 * beat - 0.01), both=True, width=0.8)
    say(c, 1.79, FOOT + 3.5 * beat, "85 cm", pos="right", gap=0)


def ion(c, x, y):
    c.circle((x, y), 0.026, fill=tint("plastid", 0.7), color="muted", width=0.6, n=16)


def rust(c, x, y, r=0.03):
    c.polygon(oval(x, y, r, 0.75 * r, n=7), fill=tint("accent", 0.1), color=None)


@figure("e4-04-iron-sea", size=(W, H), aspect="equal",
        alt="Panel a: a wall of reddish hard layers and grey soft layers in turn, about 85 centimetres from one hard layer to the next, with a person for scale. Panel b: a cut through an old"
            " sea. Hot springs give out dissolved iron, which rises along a slope into the light. There some cells give off oxygen that meets the iron, and others take light and iron"
            " without oxygen. From both, red grains fall and form striped layers.")
def iron_sea(c):
    c.view(0, W, 0, H)
    wall(c)
    x0, x1, top = 2.3, W - 0.04, H - 0.06
    sea = 2.86
    c.polygon(rect(x0, FOOT, x1, sea), fill=tint("water", 0.42), color=None)
    c.polygon(rect(x0, 1.92, x1, sea), fill=tint("water", 0.66), color=None)
    c.polygon(rect(x0, sea, x1, top), fill=tint("rna", 0.88), color=None)
    c.segment((x0, sea), (x1, sea), color="water", width=1.0)
    bed = curve([(x0, 0.56), (2.6, 0.58), (2.78, 0.74), (2.9, 0.6), (3.2, 0.72), (3.6, 1.05), (4.1, 1.26), (4.7, 1.32), (x1, 1.36)], n=10)
    c.polygon(np.concatenate([bed, [(x1, FOOT), (x0, FOOT)]]), fill=ROCK, color="ink", width=0.8)
    shelf = np.array([p for p in bed if p[0] >= 3.7])
    for k in range(5):
        a, b = shelf + (0, 0.055 * k), shelf + (0, 0.055 * (k + 1))
        c.polygon(np.concatenate([a, b[::-1]]), fill=RUST if k % 2 == 0 else tint("muted", 0.75), color="ink", width=0.4)
    # the hot spring and its iron
    for dx, h in ((0.0, 0.3), (0.08, 0.42), (-0.07, 0.36)):
        c.spline([(2.78 + dx, 0.76), (2.76 + dx * 1.6, 0.76 + h / 2), (2.8 + dx * 2, 0.76 + h)], color="muted", width=1.1)
    rng = sh.rng("e4-04-iron", 8)
    way = curve([(2.8, 1.12), (3.0, 1.4), (3.25, 1.62), (3.5, 1.82), (3.72, 2.02)], n=16)
    for p in way[::3]:
        for _ in range(2):
            ion(c, p[0] + 0.2 * (rng.rand() - 0.5), p[1] + 0.2 * (rng.rand() - 0.5))
    c.arrow((3.3, 1.42), (3.72, 1.78), color="ink", width=1.0)
    say(c, x0 + 0.06, 0.45, "hot spring", pos="right", gap=0)
    say(c, x0 + 0.06, 1.72, ["dissolved", "iron"], pos="right", gap=0)
    # light
    for x in (2.62, 2.8, 2.98):
        c.arrow((x - 0.1, top - 0.06), (x, 2.5), color="rna", width=1.2)
    say(c, 3.1, 3.12, "light", pos="right", gap=0)
    # way 1: oxygen
    pair(c, 3.62, 2.62, 0.075, turn=10)
    pair(c, 3.96, 2.68, 0.075, turn=-15)
    for x, y in ((3.66, 2.38), (3.85, 2.42), (3.98, 2.36), (3.8, 2.26)):
        for s in (-0.024, 0.024):
            c.circle((x + s, y), 0.032, fill="white", color="plastid", width=0.7, n=18)
    # way 2: light and iron
    for x, y, t in ((4.62, 2.52, 20), (4.85, 2.64, -25), (4.98, 2.42, 10)):
        c.polygon(oval(x, y, 0.1, 0.045, turn=t), fill=tint("signal", 0.5), color="ink", width=0.7)
    for x, y in ((4.56, 2.32), (4.76, 2.36), (5.06, 2.24), (4.9, 2.27)):
        ion(c, x, y)
    # rust falls
    for cx in (3.86, 4.82):
        for k in range(16):
            u = rng.rand()
            y = 2.14 - 0.5 * u
            rust(c, cx + 0.36 * (rng.rand() - 0.5), y, 0.022 + 0.014 * rng.rand())
    say(c, 3.84, 2.96, "1")
    say(c, 4.8, 2.96, "2")
    c.polygon(rect(x0, FOOT, x1, top), fill=None, color="ink", width=0.8)
    say(c, 0.86, 0.17, "(a)~a wall of stripes")
    say(c, (x0 + x1) / 2, 0.17, "(b)~two ways to rust")
