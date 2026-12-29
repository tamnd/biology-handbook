"""B1, Chapter 13, fig:b1-13-germ-free-strip (section 3). Four steps from a womb to a family of germ-free mice."""

import math

import numpy as np

from _b1_13 import FAINT, GREY, PALE, SHADE, SOFT, line, mouse, oval, put, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 3.50
VX, VY = 2.55, 1.32
WATER = tint("muted", 0.72)


def pup(c, x, y, s, angle=0.0):
    q = put(x, y, s, angle=angle)
    c.polygon(q(sh.spline([(-0.42, -0.10), (-0.30, 0.18), (0.0, 0.26), (0.25, 0.20), (0.46, 0.0), (0.36, -0.14), (0.12, -0.10), (-0.05, -0.16), (-0.25, -0.24)], 6, closed=True)), fill=SOFT, color="ink", width=0.6)
    c.polygon(q(oval(0.28, 0.05, 0.035, 0.035, 12)), fill="ink", color=None)


def womb(c, x, y, s, n=3):
    """Two horns that meet below, each with n swellings."""
    for m in (-1, 1):
        t = np.linspace(0, 1, 90)
        a = np.radians(-90 + m * 128 * t)
        p = np.stack([x + s * 0.62 * np.cos(a) * 1.25, y + s * 0.50 * np.sin(a)], axis=1)
        v = s * (0.20 + 0.15 * np.abs(np.sin(np.pi * n * t)) ** 0.8) * np.clip((1 - t) / 0.05, 0.25, 1)
        c.polygon(sh.tube(p, v), fill=SHADE, color="ink", width=0.9)
        for k in range(n):
            i = int((k + 0.5) / n * 89)
            d = p[min(i + 1, 89)] - p[i - 1]
            pup(c, *p[i], 0.27 * s, math.degrees(math.atan2(d[1], d[0])))
        e = p[-1]
        c.path([e + np.array([-0.05, 0.03]) * s, e + np.array([0.05, -0.03]) * s], color="ink", width=2.2)
    c.polygon(oval(x, y - 0.50 * s, 0.10 * s, 0.13 * s), fill=SHADE, color="ink", width=0.9)
    c.path([(x - 0.09 * s, y - 0.62 * s), (x + 0.09 * s, y - 0.62 * s)], color="ink", width=2.6)


@figure("b1-13-germ-free-strip", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Four panels. Panel a: a womb with six small young mice inside, tied at its ends. Panel b: the womb hangs in a bath of liquid that leads under a wall "
            "into a tent. Panel c: a tent with two gloves in its wall and a filter at the air pipe, and inside a mouse with small young. Panel d: a dish without "
            "colonies, a microscope and a strand of DNA with a question mark.")
def strip(a, b, d, e):
    for c in (a, b, d, e):
        c.view(0, VX, 0, VY)
    womb(a, VX / 2, 0.70, 0.98)
    a.caption = "the closed womb"
    # bath under the wall of the tent
    c = b
    c.polygon([(0.45, 0.10), (2.10, 0.10), (2.10, 0.66), (0.45, 0.66)], fill=WATER, color=None)
    c.path([(0.45, 0.82), (0.45, 0.10), (2.10, 0.10), (2.10, 0.82)], color="ink", width=1.4)
    c.path([(0.45, 0.66), (2.10, 0.66)], color="ink", width=0.7)
    c.path([(1.42, 1.28), (1.42, 0.36)], color="ink", width=2.0)
    c.spline([(1.42, 1.27), (1.80, 1.25), (2.06, 1.10), (2.10, 0.82)], color="ink", width=1.4)
    c.polygon(sh.blob(0.17, 0.12, 0.05, rs=sh.rng("b1-13", "bag")) + np.array([0.93, 0.42]), fill=SHADE, color="ink", width=0.9)
    c.path([(0.93, 0.54), (0.93, 0.92)], color="ink", width=0.8)
    c.path([(0.89, 0.555), (0.97, 0.555)], color="ink", width=2.0)
    c.spline([(1.14, 0.34), (1.42, 0.22), (1.66, 0.34), (1.72, 0.60)], color="accent", width=1.8)
    c.arrow((1.715, 0.55), (1.725, 0.86), color="accent", width=1.8)
    say(c, 0.72, 1.06, "outside")
    say(c, 1.72, 1.06, "tent")
    c.caption = "through the bath into the tent"
    # the tent
    c = d
    c.polygon(sh.spline([(0.25, 0.12), (0.22, 0.70), (0.40, 1.04), (0.90, 1.12), (1.65, 1.12), (2.15, 1.04), (2.33, 0.70), (2.30, 0.12)], 8), fill=FAINT, color="ink", width=1.4)
    c.path([(0.10, 0.12), (2.45, 0.12)], color="ink", width=1.6)
    c.path([(1.95, 1.08), (1.95, 1.27), (2.45, 1.27)], color="ink", width=2.0)
    c.polygon([(1.84, 1.10), (2.06, 1.10), (2.06, 1.22), (1.84, 1.22)], fill="white", color="ink", width=0.9)
    for u in (1.89, 1.95, 2.01):
        c.path([(u, 1.10), (u, 1.22)], color="ink", width=0.6)
    for x in (0.62, 1.02):
        p = sh.spline([(x, 1.09), (x + 0.05, 0.92), (x + 0.10, 0.76)], 6)
        c.polygon(sh.tube(p, np.linspace(0.17, 0.09, len(p))), fill="white", color="ink", width=0.8)
        for f in (-0.045, -0.015, 0.015, 0.045):
            c.path([(x + 0.10 + f * 0.6, 0.77), (x + 0.12 + f * 1.5, 0.65)], color="ink", width=1.6)
        c.path([(x - 0.12, 1.10), (x + 0.12, 1.10)], color="ink", width=2.4)
    mouse(c, 1.12, 0.31, 0.92, fill=PALE)
    for x, y in ((1.68, 0.20), (1.88, 0.20), (2.07, 0.20), (1.78, 0.29), (1.98, 0.29)):
        pup(c, x, y, 0.19)
    c.caption = "a germ-free nurse for the young"
    # tests
    c = e
    c.polygon(oval(0.45, 0.62, 0.34, 0.20), fill=PALE, color="ink", width=0.9)
    c.polygon(oval(0.45, 0.67, 0.34, 0.20), fill="white", color="ink", width=0.9)
    q = put(1.28, 0.66, 0.95)
    c.polygon(q([(-0.28, -0.42), (0.28, -0.42), (0.28, -0.34), (-0.28, -0.34)]), fill=GREY, color="ink", width=0.8)
    line(c, *q([(0.10, 0.18), (0.26, 0.05), (0.27, -0.18), (0.13, -0.35)]), width=4.0, color=GREY)
    c.path(q([(-0.20, -0.14), (0.20, -0.14)]), color="ink", width=2.2)
    c.polygon(sh.place(sh.capsule(0.52, 0.12, 24), tuple(q([(-0.02, 0.16)])[0]), 112, 0.95), fill="white", color="ink", width=0.9)
    t = np.linspace(0, 1, 60)
    y = 0.22 + 0.84 * t
    for s in (0, math.pi):
        c.path(np.stack([2.02 + 0.11 * np.sin(t * 3.4 * math.pi + s), y], axis=1), color="accent" if s else "ink", width=1.6)
    for u in np.linspace(0.05, 0.95, 13):
        g = 0.11 * math.sin(u * 3.4 * math.pi)
        c.path([(2.02 - g, 0.22 + 0.84 * u), (2.02 + g, 0.22 + 0.84 * u)], color="ink", width=0.6)
    c.text((2.35, 0.64), r"\textbf{?}")
    c.caption = "a test each week"
