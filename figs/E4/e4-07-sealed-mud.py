"""E4, Chapter 7, fig:e4-07-sealed-mud (04-mud-that-kept-soft-bodies.md). From animal to film, after the account of
Gaines and others 2012. The thickness of the layers is not to scale; the cloud of mud and the animals are restored."""

import numpy as np

from _e4_07 import CODE, DARK, LIVE, MUD, SEA, arthropod, curve, ottoia, paint, say, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 3.1
R = 2.46
FLOOR = 0.34                    # the old sea floor
NEW = 0.72                      # the floor after the flow
CRUST = "white"


def ground(c, words, new=False):
    c.view(-0.02, 2.5, -0.02, 1.16)
    c.caption = words
    c.polygon([(0, FLOOR), (R, FLOOR), (R, 1.14), (0, 1.14)], fill=SEA, color=None)
    c.polygon([(0, 0), (R, 0), (R, FLOOR), (0, FLOOR)], fill=DARK, color=None)
    if new:
        c.polygon([(0, FLOOR), (R, FLOOR), (R, NEW), (0, NEW)], fill=MUD, color=None)
    c.segment((0, FLOOR), (R, FLOOR), color="muted" if new else "ink", width=0.8)


def bodies(c):
    paint(c, arthropod(), 0.40, 0.40, 0.62, width=0.7)
    paint(c, ottoia(curve([(1.36, 0.50), (1.60, 0.54), (1.84, 0.50), (2.06, 0.54)], 8), 0.11), 0, 0, 1, width=0.6)




def crust(c):
    c.polygon([(0, NEW), (R, NEW), (R, NEW + 0.09), (0, NEW + 0.09)], fill=CRUST, color="ink", width=0.8)
    for k in range(10):
        c.segment((0.12 + 0.25 * k, NEW), (0.20 + 0.25 * k, NEW + 0.09), color="muted", width=0.5)


@figure("e4-07-sealed-mud", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Four cuts through the sea floor. In a a cloud of mud runs over a worm and an arthropod. In b both lie in the mud under a hard pale crust. In c arrows of sulfate from the sea water stop at the crust. In d many layers press down, and the bodies are thin dark lines.")
def sealed(a, b, c, d):
    ground(a, "bury")
    paint(a, arthropod(), 1.10, FLOOR, 0.46, width=0.6)
    paint(a, ottoia(curve([(1.72, FLOOR + 0.05), (1.92, FLOOR + 0.07), (2.10, FLOOR + 0.05), (2.28, FLOOR + 0.10)], 8), 0.10), 0, 0, 1, width=0.6)
    top = curve([(0, 1.02), (0.22, 1.00), (0.42, 0.90), (0.62, 0.92), (0.80, 0.78), (0.96, 0.72), (1.04, 0.54), (0.98, FLOOR)], 8)
    a.polygon(np.vstack([top, [(0, FLOOR)]]), fill=MUD, color="ink", width=0.9)
    for q in ([(0.30, 0.62), (0.44, 0.72), (0.55, 0.62), (0.44, 0.55)], [(0.68, 0.56), (0.79, 0.64), (0.88, 0.55), (0.80, 0.48)]):
        a.path(curve(q, 8), color="muted", width=1.0)
    a.arrow((0.92, 0.98), (1.42, 0.98), color="ink", width=1.4)
    say(a, 0.36, 0.44, "mud")
    say(a, 1.88, 0.98, "sea water")
    ground(b, "seal", True)
    bodies(b)
    crust(b)
    say(b, 1.23, 0.98, "a crust of lime")
    ground(c, "starve", True)
    bodies(c)
    crust(c)
    for x in (0.30, 0.68, 1.78, 2.16):
        c.arrow((x, 1.08), (x, NEW + 0.12), color="ink", width=1.4)
    say(c, 1.23, 0.98, "sulfate")
    rs = sh.rng("microbes", 3)
    for x0, y0, dx, dy in ((0.74, 0.485, 0.42, 0.115), (1.72, 0.52, 0.40, 0.07)):
        for k in range(16):
            t = 2 * np.pi * k / 16
            c.circle((x0 + dx * np.cos(t) + rs.uniform(-0.03, 0.03), y0 + dy * np.sin(t) + rs.uniform(-0.015, 0.015)), 0.013, n=8, fill="ink", color=None)
    say(c, 1.23, 0.16, "few microbes at work")
    d.view(-0.02, 2.5, -0.02, 1.16)
    d.caption = "press"
    ys = [0, 0.11, 0.30, 0.38, 0.43, 0.58, 0.72, 0.84, 0.98, 1.14]
    for k, (u, v) in enumerate(zip(ys, ys[1:])):
        d.polygon([(0, u), (R, u), (R, v), (0, v)], fill=CRUST if k == 3 else (DARK if k % 2 == 0 else MUD), color="ink", width=0.6)
    d.path([(0.55, 0.34), (0.88, 0.348), (1.16, 0.34)], color="ink", width=2.4)
    d.path([(1.38, 0.335), (1.74, 0.345), (2.06, 0.335)], color="ink", width=2.4)
    say(d, 1.23, 0.21, "two dark films")
    for x in (0.40, 2.06):
        d.arrow((x, 1.08), (x, 0.66), color="ink", width=1.6)
