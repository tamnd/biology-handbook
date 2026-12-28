"""A1, Chapter 8, fig:a1-08-opening-plate (index.md). A garden at night with the soil cut open, and earthworms at their burrows."""

import numpy as np

from _a1_08 import lead, say, w, worm
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.4
GROUND = 1.86
SOIL = tint("muted", 0.80)
NIGHT = tint("ink", 0.74)
LEAF = tint("ink", 0.50)


def leaf(c, x, y, s, angle, fill=LEAF):
    p = sh.spline([(-0.5, 0.0), (-0.25, 0.20), (0.08, 0.22), (0.5, 0.0), (0.08, -0.22), (-0.25, -0.20)], 8, closed=True)
    q = lambda v: sh.place(v, (x, y), angle, s)
    c.polygon(q(p), fill=fill, color="ink", width=0.8)
    c.path(q([(-0.72, 0.0), (0.44, 0.0)]), color="ink", width=0.8)
    for u in (-0.28, -0.05, 0.18):
        for m in (1, -1):
            c.path(q([(u, 0), (u + 0.13, m * 0.13)]), color="ink", width=0.45)


def burrow(c, x, low, wide=0.17, bend=0.05):
    p = sh.spline([(x, GROUND + 0.012), (x + bend * 0.4, GROUND - 0.3 * (GROUND - low)), (x + bend, low + 0.3 * (GROUND - low)), (x, low)], 10)
    nr = sh.normals(p) * wide / 2
    a = np.radians(np.linspace(0, 180, 16))
    sg = 1 if (p + nr)[-1][0] > x else -1
    foot = np.stack([x + sg * wide / 2 * np.cos(a), low - wide / 2 * np.sin(a)], axis=1)
    c.polygon(np.vstack([p + nr, foot, (p - nr)[::-1]]), fill="white", color=None)
    c.path(np.vstack([p + nr, foot, (p - nr)[::-1]]), color="ink", width=0.8)


@figure("a1-08-opening-plate", size=(W, H), aspect="equal",
        alt="A night scene in a garden, cut open like a cake. Above the ground a long worm with narrow rings lies stretched over the soil between two dead "
            "leaves and grass. Its rear end is still in an upright burrow. A leaf is stuck with its tip in a second burrow. Below the ground a second worm "
            "sits in its burrow. At the right edge a torch shines on the worm, above the tip of a shoe.")
def plate(c):
    c.view(0, W, 0, H)
    c.polygon([(0.02, GROUND), (W - 0.02, GROUND), (W - 0.02, H - 0.02), (0.02, H - 0.02)], fill=NIGHT, color=None)
    c.polygon([(4.66, 2.99), (4.50, 2.83), (0.95, GROUND), (4.12, GROUND)], fill=tint("ink", 0.90), color=None)
    rs = sh.rng("a1-08", "grass")
    for x in (0.22, 0.34, 1.02, 1.12, 2.62, 2.72, 2.84, 3.42, 3.52, 4.18, 4.28):
        tall, lean = rs.uniform(0.35, 0.62), rs.uniform(-0.16, 0.16)
        t = np.linspace(0, 1, 9)
        c.polygon(sh.tube(np.stack([x + lean * t**2, GROUND - 0.02 + tall * t], axis=1), 0.045 * (1.12 - t)), fill=tint("ink", 0.30), color=None)
    c.polygon([(0.02, 0.02), (W - 0.02, 0.02), (W - 0.02, GROUND), (0.02, GROUND)], fill=SOIL, color=None)
    c.segment((0.02, GROUND), (W - 0.02, GROUND), color="ink", width=1.2)
    for _ in range(46):
        x, y = rs.uniform(0.1, W - 0.1), rs.uniform(0.08, GROUND - 0.12)
        if min(abs(x - 0.72), abs(x - 1.62), abs(x - 3.86)) > 0.22 and not (2.0 < x < 3.4 and 0.55 < y < 1.65):
            c.polygon(sh.blob(rs.uniform(0.015, 0.05), rs.uniform(0.012, 0.03), 0.15, rs=rs, n=12) + np.array([x, y]), fill=tint("ink", 0.60), color=None)
    burrow(c, 0.72, 0.85)
    burrow(c, 1.62, 0.55, bend=0.04)
    burrow(c, 3.86, 0.30, bend=-0.06)
    leaf(c, 0.75, GROUND + 0.20, 0.72, -86)
    leaf(c, 1.30, GROUND + 0.09, 0.44, 8)
    leaf(c, 3.72, GROUND + 0.09, 0.50, 171)
    skin = tint("accent", 0.55)
    worm(c, [(1.63, 0.82), (1.64, 1.30), (1.62, 1.72), (1.72, 1.94), (2.05, 1.92), (2.55, 1.93), (2.95, 1.94), (3.20, 2.06)], 0.125, 62, fill=skin, width=0.7, belt=(0.70, 0.80), saddle=tint("accent", 0.82), ends=(0.03, 0.07))
    worm(c, [(3.85, 0.38), (3.82, 0.75), (3.83, 1.10), (3.86, 1.42)], 0.115, 40, fill=skin, width=0.7, belt=(0.66, 0.78), saddle=tint("accent", 0.82), ends=(0.04, 0.09))
    # shoe and torch
    c.spline([(W - 0.02, 2.44), (5.05, 2.42), (4.84, 2.24), (4.55, 2.13), (4.42, 2.00), (4.44, GROUND + 0.05), (W - 0.02, GROUND + 0.05)], fill=tint("ink", 0.25), color="ink", width=0.9)
    c.segment((4.42, GROUND + 0.04), (W - 0.02, GROUND + 0.04), color="white", width=1.0)
    q = lambda v: sh.place(v, (4.84, 3.05), 38, 1.0)
    c.polygon(q([(-0.28, -0.13), (-0.12, -0.08), (0.42, -0.08), (0.42, 0.08), (-0.12, 0.08), (-0.28, 0.13)]), fill="white", color="ink", width=1.0)
    c.path(q([(-0.12, -0.08), (-0.12, 0.08)]), color="ink", width=0.8)
    say(c, 2.72, 1.42, "worm on the surface")
    lead(c, (2.55, 1.52), (2.45, 1.86))
    say(c, 2.72, 1.05, "tail in the burrow")
    lead(c, (2.05, 1.05), (1.72, 1.05))
    say(c, 2.72, 0.68, "worm in its burrow")
    lead(c, (3.38, 0.68), (3.76, 0.68))
