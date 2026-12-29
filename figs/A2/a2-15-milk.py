"""A2, Chapter 15, fig:a2-15-milk (section 7). A school drawing of the breast in a cut, and three alveoli at work on one duct."""

import numpy as np

from _a2_15 import FAINT, GREY, ROSE, SHADE, alveolus, closed, lead, num, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

PANELS = 4           # the numbers 1 to 4 in the drawing are the four steps
W, H = w(1), 3.10
MILK = "#FFF4D6"


def bunch(c, p, turn, s=0.085):
    a = np.radians(turn)
    d, e = np.array([np.cos(a), np.sin(a)]), np.array([-np.sin(a), np.cos(a)])
    for u, v in ((0.4, 0.0), (1.1, 0.95), (1.1, -0.95), (1.75, 0.0), (2.35, 0.95), (2.35, -0.95)):
        q = np.asarray(p) + s * (u * d + v * e)
        c.circle(q, s * 0.86, fill=ROSE, color="ink", width=0.7)


def net(c, x, y, a, b, color="accent"):
    """The net of thin muscle cells: arcs around the ball."""
    for k in range(6):
        t0 = 60 * k + 8
        t = np.radians(np.linspace(t0, t0 + 44, 12))
        r = 1.09 + 0.02 * np.sin(np.linspace(0, np.pi, 12))
        c.path(np.stack([x + a * r * np.cos(t), y + b * r * np.sin(t)], axis=1), color=color, width=2.0)


@figure("a2-15-milk", size=(W, H), aspect="equal", panels=2, cols=2,
        alt="Two panels. Panel a: a simple side cut of a breast with ducts that branch from the nipple to bunches of small round alveoli. Panel b: three alveoli drawn large on one duct, each a ring of "
            "milk-making cells with a net of thin muscle cells around it. The first is full, with the word prolactin and the word make. The second is squeezed, and milk flows into the duct, with the word "
            "oxytocin and the word squeeze. The third is empty and small, with the words empty: make fast. The numbers 1 to 4 are the steps, with 1 at the nipple.")
def milk(a, b):
    for c in (a, b):
        c.view(0, 2.62, 0, 2.60)
    a.caption = "the breast in a cut"
    b.caption = "three alveoli"
    skin = sh.spline([(2.12, 2.52), (1.80, 2.30), (1.34, 2.02), (0.92, 1.70), (0.64, 1.36), (0.54, 1.10), (0.62, 0.80), (0.92, 0.46), (1.40, 0.27), (1.88, 0.22), (2.12, 0.08)], 12)
    a.polygon(np.concatenate([skin, [(2.16, 0.10), (2.16, 2.52)]]), fill=FAINT, color=None)
    a.path(skin, color="ink", width=1.2)
    a.polygon([(2.14, 0.08), (2.46, 0.08), (2.46, 2.54), (2.14, 2.54)], fill=GREY, color="ink", width=0.8)
    a.polygon(closed([(0.58, 1.19), (0.44, 1.17), (0.40, 1.08), (0.45, 1.00), (0.58, 0.98)]), fill=ROSE, color="ink", width=1.0)
    start = np.array((0.46, 1.085))
    for end, bend, turn in (((1.46, 1.66), (0.96, 1.24), 42), ((1.62, 1.28), (1.04, 1.15), 10), ((1.60, 0.92), (1.02, 1.05), -10), ((1.38, 0.66), (0.92, 0.94), -42)):
        p = sh.spline([start, bend, end], 12)
        a.path(p, color="ink", width=3.4)
        a.path(p, color=MILK, width=2.1)
        if abs(turn) < 20:
            bunch(a, end, turn)
            continue
        m = p[len(p) * 5 // 8]
        side = 48 if turn > 0 else -48
        t = np.radians(turn + side)
        q = m + 0.13 * np.array([np.cos(t), np.sin(t)])
        a.path([m, q], color="ink", width=2.6)
        a.path([m, q], color=MILK, width=1.4)
        bunch(a, q, turn + side, 0.055)
        bunch(a, end, turn)
    num(a, 0.20, 1.085, 1)
    say(a, 0.60, 2.10, "alveoli")
    lead(a, (0.76, 2.00), (1.50, 1.72))
    say(a, 0.36, 0.42, "duct")
    lead(a, (0.44, 0.52), (0.84, 0.985))
    say(a, 1.90, 0.56, "fat")

    y = 1.38
    duct = 0.62
    xs = (0.44, 1.34, 2.18)
    b.path([(0.02, duct), (2.362, duct)], color="ink", width=11.0)
    for x in xs:
        b.path([(x, duct), (x, y - 0.20)], color="ink", width=7.4)
    b.path([(0.0, duct), (2.35, duct)], color=MILK, width=9.4)
    for x in xs:
        b.path([(x, duct), (x, y - 0.22)], color=MILK, width=5.8)
    for x, sx, r, room in ((xs[0], 1.0, 0.37, MILK), (xs[1], 0.88, 0.30, MILK), (xs[2], 1.0, 0.25, "white")):
        alveolus(b, x, y, r, sx, room=room)
        net(b, x, y, r * sx, r)
    x = xs[1]
    for d in (-1, 1):
        b.arrow((x + 0.44 * d, y), (x + 0.32 * d, y), color="ink", width=1.6)
    b.arrow((x, y - 0.12), (x, duct + 0.10), color="ink", width=1.4)
    b.arrow((1.20, duct), (0.62, duct), color="ink", width=1.4)
    for x, k, first, second in ((xs[0], 2, "prolactin:", "make"), (xs[1], 3, "oxytocin:", "squeeze"), (xs[2], 4, "empty:", "make fast")):
        num(b, x, 2.42, k)
        say(b, x, 2.20, first)
        say(b, x, 2.03, second)
    say(b, 1.18, 0.34, "duct to the nipple")
