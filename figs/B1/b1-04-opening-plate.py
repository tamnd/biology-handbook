"""B1, Chapter 4, fig:b1-04-opening-plate (index.md). White threads on a sunken leaf under mangroves, and the leaf edge through a lens."""

import numpy as np

from _b1_04 import CODE, MUD, curve, rod, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.35
SEA = tint("membrane", 0.80)
BARK = tint("membrane", 0.12)
LEAF = tint("membrane", 0.52)
LENS = (4.02, 1.60)
R = 1.12


def root(c, pts, wide):
    p = curve(pts, 80)
    c.polygon(sh.tube(p, np.linspace(wide, wide * 0.6, 80)), fill=BARK, color="ink", width=0.6)


def thread(c, foot, tip, sway, wide, width=0.6):
    m = (np.asarray(foot) + tip) / 2 + (sway, 0)
    c.polygon(rod([foot, m, tip], wide, 60), fill="white", color="ink", width=width)


@figure("b1-04-opening-plate", size=(W, H), aspect="equal",
        alt="A cut through shallow brown water among the arched roots of mangroves. On the mud lies a sunken oval leaf. A row of thin white threads stands on "
            "its edge. At the right a round lens shows the leaf edge enlarged, with four white threads and the tips of a pair of tweezers beside one of them.")
def plate(c):
    rng = np.random.default_rng(4)
    c.view(0, W, 0, H)
    top = 2.72
    c.polygon([(0, 0.3), (W, 0.3), (W, top), (0, top)], fill=SEA, color=None)
    c.spline([(x, top + 0.02 * np.sin(5 * x)) for x in np.linspace(0, W, 40)], color="ink", width=0.9)
    root(c, [(1.02, H + 0.3), (0.82, 2.85), (0.42, 1.9), (0.30, 0.45)], 0.15)
    root(c, [(1.02, H + 0.3), (1.25, 2.95), (1.75, 2.2), (1.95, 0.5)], 0.15)
    root(c, [(1.25, H + 0.3), (1.75, 3.02), (2.25, 2.55), (2.60, 1.6), (2.70, 0.5)], 0.13)
    root(c, [(0.62, 2.36), (0.18, 2.0), (0.02, 1.2)], 0.09)
    mud = [(0, 0), (0, 0.50)] + [(x, 0.48 + 0.05 * np.sin(2.1 * x + 1)) for x in np.linspace(0.1, W - 0.1, 30)] + [(W, 0.5), (W, 0)]
    c.polygon(mud, fill=MUD, color="ink", width=0.7)
    for x in np.linspace(0.15, W - 0.2, 26):
        y = rng.uniform(0.08, 0.36)
        c.path([(x, y), (x + rng.uniform(0.05, 0.13), y + 0.01)], color="ink", width=0.5)
    # the sunken leaf, lying on the mud, seen a little from above
    up = [(0.62, 0.60), (0.85, 0.74), (1.20, 0.80), (1.55, 0.76), (1.82, 0.62)]
    low = [(1.82, 0.62), (1.50, 0.49), (1.15, 0.45), (0.85, 0.50), (0.62, 0.60)]
    c.polygon(np.vstack([sh.spline(np.array(up), 12), sh.spline(np.array(low), 12)]), fill=LEAF, color="ink", width=0.9)
    c.spline([(0.42, 0.59), (0.62, 0.60), (1.20, 0.63), (1.80, 0.62)], color="ink", width=0.7)
    edge = curve(up, 100)
    for k in np.linspace(12, 88, 11):
        p = edge[int(k)]
        thread(c, p, p + (rng.uniform(-0.025, 0.025), rng.uniform(0.17, 0.27)), rng.uniform(-0.03, 0.03), 0.026, 0.35)
    # the lens
    spot = np.array([1.46, 0.88])
    c.circle(spot, 0.20, color="ink", width=0.9)
    d = np.array(LENS) - spot
    a = np.arctan2(d[1], d[0])
    for s in (1, -1):
        n = np.array([-np.sin(a), np.cos(a)]) * s
        c.path([spot + n * 0.20, np.array(LENS) + n * R], color="ink", width=0.6)
    c.circle(LENS, R, fill=SEA, color=None)
    t = np.linspace(np.pi + 0.40, 2 * np.pi - 0.62, 60)
    rim = np.array([(LENS[0] + R * np.cos(k), LENS[1] + R * np.sin(k)) for k in t])
    side = curve([rim[-1], (LENS[0] + 0.45, LENS[1] - 0.50), (LENS[0] - 0.30, LENS[1] - 0.42), rim[0]], 60)
    c.polygon(np.vstack([rim, side]), fill=LEAF, color="ink", width=0.9)
    for u in (-0.55, -0.15, 0.25):
        c.spline([(LENS[0] + u + 0.22, LENS[1] - 0.53), (LENS[0] + u + 0.08, LENS[1] - 0.66), (LENS[0] + u, LENS[1] - 0.86)], color="ink", width=0.5)
    for x, tip, sway in ((-0.62, (-0.72, 0.38), 0.08), (-0.25, (-0.28, 0.62), -0.09), (0.12, (0.05, 0.40), 0.07), (0.50, (0.42, 0.28), -0.05)):
        f = np.array([LENS[0] + x, np.interp(LENS[0] + x, side[::-1, 0], side[::-1, 1]) - 0.02])
        q = np.array(LENS) + tip
        thread(c, f, q, sway, 0.085, 0.8)
        for k in (1, 2):
            c.circle(q + (0.004 * k, 0.055 * k - 0.005), 0.040, fill="white", color="ink", width=0.7)
    # tweezers, from the right, beside the fourth thread
    m = np.array(LENS)
    for tip, mid, far in (((0.55, 0.10), (0.66, 0.42), (0.725, 0.775)), ((0.62, 0.04), (0.80, 0.27), (0.935, 0.500))):
        arm = curve([m + tip, m + mid, m + far], 40)
        c.polygon(sh.tube(arm, np.linspace(0.025, 0.11, 40)), fill=tint("ink", 0.55), color="ink", width=0.7)
    c.circle(LENS, R, color="ink", width=2.0)
