"""E4, Chapter 8, fig:e4-08-loss-in-steps (05-ice-on-the-sahara.md). The usual account of the first great loss on one coast, in four steps.

A coast cut from the side, not to scale. The order of the steps follows Harper and co-workers (2014) and Bond and Grasby
(2020): full seas, ice and a fall of the sea, melting with water that holds little oxygen, and few kinds with wide homes."""

import numpy as np

from _e4_08 import HARD, curve, horn_coral, lamp_shell, say, trilobite_side
from bhb.figlib import figure, tint

PANELS = 4
WIDE, HIGH = 2.55, 1.42
COAST = curve([(0, 1.00), (0.35, 0.94), (0.62, 0.74), (0.86, 0.565), (1.3, 0.53), (1.72, 0.50), (1.92, 0.46), (2.12, 0.25), (2.3, 0.12), (WIDE, 0.08)], 12)
ROCK, WATER, DARK = tint("muted", 0.66), tint("water", 0.78), tint("ink", 0.42)
FULL, DOWN = 0.93, 0.31


def ground(x):
    return float(np.interp(x, COAST[:, 0], COAST[:, 1]))


def coast(c, level):
    c.view(0, WIDE, 0, HIGH)
    k = COAST[:, 1] < level
    p = COAST[k]
    x0 = float(np.interp(-level, -COAST[:, 1], COAST[:, 0]))
    c.polygon(np.vstack([[(x0, level)], p, [(WIDE, level)]]), fill=WATER, color=None)
    c.segment((x0, level), (WIDE, level), color="water", width=1.2)


def land(c):
    c.polygon(np.vstack([COAST, [(WIDE, 0), (0, 0)]]), fill=ROCK, color=None)
    c.path(COAST, color="ink", width=1.0)


def ice(c, wide, high):
    x = np.linspace(0, wide, 30)
    top = [ground(a) + 0.01 + high * (1 - (a / wide) ** 2) ** 0.5 for a in x]
    c.polygon(np.vstack([np.stack([x, top], 1), [(a, ground(a)) for a in x[::-1]]]), fill="white", color="ink", width=1.0)


def lily(c, x):
    y = ground(x)
    c.spline([(x, y), (x + 0.012, y + 0.08), (x, y + 0.17)], color="ink", width=1.8)
    for f in np.linspace(-1, 1, 7):
        c.spline([(x, y + 0.17), (x + 0.055 * f, y + 0.24), (x + 0.10 * f, y + 0.345 - 0.05 * f * f)], color="ink", width=0.8)


def shell(c, x, s=0.17, t=0.0, fill=HARD):
    lamp_shell(c, x, ground(x) + 0.005, s, t, ribs=6, fill=fill, width=0.6)


def empty(c, xs):
    for k, x in enumerate(xs):
        p = curve([(-0.075, 0.0), (-0.06, 0.05), (0.0, 0.075), (0.06, 0.05), (0.075, 0.0)], 5)
        y = ground(x) + 0.012
        if k % 2:
            p = p * np.array([1, -1]) + np.array([0, 0.075])
        c.polygon(p + np.array([x, y]), fill="white", color="ink", width=0.7)


@figure("e4-08-loss-in-steps", size=(5.29, 3.55), aspect="equal", panels=PANELS, cols=2,
        alt="One coast in four pictures: a full sea with many animals; ice on land, a low sea and dry shells; a dark layer of water over the shelf; a full sea with one kind of shell.")
def steps(a, b, c, d):
    coast(a, FULL)
    land(a)
    lily(a, 1.30)
    shell(a, 0.97, 0.15)
    shell(a, 1.12, 0.12)
    horn_coral(a, 1.55, ground(1.55) - 0.01, 0.25, width=0.5, arms=False)
    trilobite_side(a, 1.86, ground(1.86) - 0.01, 0.26, width=0.5)
    a.caption = "full seas"
    coast(b, DOWN)
    land(b)
    ice(b, 0.60, 0.36)
    say(b, 0.98, 1.20, "ice")
    b.segment((0.78, 1.18), (0.42, 1.10), color="ink", width=0.6)
    empty(b, (0.95, 1.17, 1.40, 1.64))
    b.segment((1.20, FULL), (WIDE, FULL), color="water", width=0.9, dash="dashed")
    b.arrow((2.22, FULL - 0.04), (2.22, DOWN + 0.05), color="ink", width=1.0)
    for x in (2.19, 2.38):
        shell(b, x, 0.13)
    b.caption = "ice grows, the sea falls"
    coast(c, FULL)
    k = [(x, ground(x)) for x in np.linspace(0.70, 2.06, 30)]
    c.polygon(np.vstack([k, curve([(2.06, ground(2.06)), (2.05, 0.52), (1.90, 0.66), (1.6, 0.695), (1.1, 0.70), (0.665, 0.705)], 8)]), fill=DARK, color=None)
    land(c)
    ice(c, 0.30, 0.14)
    empty(c, (0.97, 1.20, 1.45, 1.70))
    say(c, 1.62, 1.18, "little oxygen")
    c.segment((1.62, 1.09), (1.62, 0.66), color="ink", width=0.6)
    c.caption = "ice melts, the sea rises"
    coast(d, FULL)
    land(d)
    for x in (1.02, 1.36, 1.72):
        shell(d, x, 0.17)
    d.caption = "few kinds, wide homes"
