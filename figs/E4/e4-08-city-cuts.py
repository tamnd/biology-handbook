"""E4, Chapter 8, fig:e4-08-city-cuts (03-the-long-straight-shells.md). Eight shapes that a cut through a fossil gives in polished stone.

The first three are cuts of one body: a cone with an opening angle of about twelve degrees, curved walls and a tube in the
middle. The slant cut is an oval, and the walls it meets are arcs. The other five are drawn from the build of each group."""

import math

import numpy as np

from _e4_08 import HARD, LIME, SHELL, W, cone, curve, moss, oval, put, say
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

H = 3.42
S = 1.22
NAMES = [["straight nautiloid,", "cut lengthwise"], ["straight nautiloid,", "cut across"], ["straight nautiloid,", "cut at a slant"], "snail",
         "sea lily stalk", "coral", "lamp shell", "moss animals"]


@figure("e4-08-city-cuts", size=(W, H), aspect="equal",
        alt="Eight squares of polished stone with the outline that a cut gives: three of a straight nautiloid, a snail, a sea lily stalk, a coral, a lamp shell and a colony of moss animals.")
def city_cuts(c):
    c.view(0, W, 0, H)
    r = np.random.default_rng(8)
    spots = []
    for k, name in enumerate(NAMES):
        x = 0.03 + S / 2 + (k % 4) * (W - 0.06 - S) / 3
        y = 2.78 if k < 4 else 1.02
        c.rounded_rect(x - S / 2, y - S / 2, x + S / 2, y + S / 2, 0.05, fill=LIME, color="ink", width=0.8)
        for a, b in r.uniform(-0.54, 0.54, (38, 2)):
            c.circle((x + a, y + b), 0.010, fill="muted", color=None, n=6)
        say(c, x, y - S / 2 - 0.13, name)
        spots.append((x, y))
    w = 1.0
    # 1 lengthwise
    x, y = spots[0]
    cone(c, (x - 0.50, y - 0.36), (x + 0.46, y + 0.30), 0.40, walls=7, room=0.26, tube=True, fill="white", width=w)
    # 2 across
    x, y = spots[1]
    c.polygon(oval(x, y, 0.36, 0.355), fill="white", color="ink", width=1.6)
    c.polygon(oval(x + 0.02, y - 0.01, 0.062), fill=HARD, color="ink", width=1.0)
    # 3 slant
    x, y = spots[2]
    q = lambda p: put(p, x, y, 1.0, 38)                                              # noqa: E731
    o = oval(0, 0, 0.50, 0.275, 120)
    c.polygon(q(o), fill="white", color="ink", width=1.6)
    for u in (-0.26, 0.0, 0.25):
        e = [v for a, v in o if abs(a - u) < 0.03]
        t = max(e)
        c.spline(q([(u, t), (u - 0.09, 0.55 * t), (u - 0.12, 0), (u - 0.09, -0.55 * t), (u, -t)]), color="ink", width=1.1)
    c.polygon(q(oval(0.05, 0.0, 0.085, 0.05)), fill=HARD, color="ink", width=0.9)
    # 4 snail: the cut goes through the axis of a flat coil
    x, y = spots[3]
    th = np.linspace(0, 2 * math.pi * 2.75, 260)
    rad = 0.045 * np.exp(0.128 * th)
    p = np.stack([x - 0.03 + rad * np.cos(th), y - 0.02 + rad * np.sin(th)], 1)
    c.polygon(p[-95:], fill="white", color=None)
    c.path(p, color="ink", width=1.8)
    c.path([p[-1], p[-95]], color="ink", width=1.0)
    # 5 sea lily stalk: a pile and a ring
    x, y = spots[4]
    for k in range(9):
        c.polygon(put(sh.capsule(0.30, 0.085), x - 0.25, y - 0.42 + 0.092 * k, 1.0, -4 + 1.0 * k), fill="white", color="ink", width=0.9)
    c.polygon(oval(x + 0.25, y + 0.08, 0.215), fill="white", color="ink", width=1.2)
    for a in np.linspace(0, 2 * math.pi, 26, endpoint=False):
        c.path([(x + 0.25 + 0.15 * math.cos(a), y + 0.08 + 0.15 * math.sin(a)), (x + 0.25 + 0.205 * math.cos(a), y + 0.08 + 0.205 * math.sin(a))], color="ink", width=0.6)
    c.polygon(oval(x + 0.25, y + 0.08, 0.058), fill=HARD, color="ink", width=1.0)
    # 6 coral wheel
    x, y = spots[5]
    c.polygon(oval(x, y, 0.40, 0.385), fill="white", color="ink", width=2.0)
    for k, a in enumerate(np.linspace(0, 2 * math.pi, 32, endpoint=False)):
        i = 0.10 if k % 2 == 0 else 0.27
        c.path([(x + i * math.cos(a), y + 0.96 * i * math.sin(a)), (x + 0.395 * math.cos(a), y + 0.38 * math.sin(a))], color="ink", width=1.1 if k % 2 == 0 else 0.7)
    # 7 lamp shell: two valves that meet at one end
    x, y = spots[6]
    q = lambda p: put(p, x, y, 1.0, 18)                                              # noqa: E731
    up = curve([(-0.40, 0.0), (-0.39, 0.13), (-0.22, 0.25), (0.05, 0.25), (0.30, 0.14), (0.46, 0.02)], 10)
    dn = curve([(-0.44, 0.03), (-0.41, -0.10), (-0.22, -0.17), (0.05, -0.15), (0.30, -0.06), (0.46, -0.005)], 10)
    c.polygon(q(np.vstack([up, dn[::-1]])), fill="white", color=None)
    c.path(q(up), color="ink", width=2.0)
    c.path(q(dn), color="ink", width=2.0)
    # 8 moss animals
    x, y = spots[7]
    moss(c, x - 0.03, y - 0.52, 1.02, width=1.0)
