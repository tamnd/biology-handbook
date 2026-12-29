"""A2, Chapter 5, fig:a2-05-five-zooms (section 3). Five closer and closer looks at one muscle, each with its scale bar."""

import numpy as np

from _a2_05 import REST, SHADE, WORK, Arm, hexes, sarcomere, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.45
ALT = ("Five panels, each a closer look at a part of the one before. Panel a, muscle: an upper arm with the muscle on its front, scale bar 10 centimetres. Panel b, "
       "bundle: a cut bundle of many round fibres side by side, scale bar 0.2 millimetres. Panel c, fibre: one long fibre with stripes across it and nuclei at its "
       "edge, cut open at one end so that rods show inside, scale bar 50 micrometres. Panel d, myofibril: one rod with a regular row of dark and pale bands, scale "
       "bar 2 micrometres. Panel e, sarcomere: one unit of the row, with thick filaments in the middle and thin ones from both ends, scale bar 1 micrometre.")


def bar(c, x, y, long, words):
    """A scale bar with its middle at (x, y) and its words to the right."""
    c.segment((x - long / 2, y), (x + long / 2, y), color="ink", width=1.8)
    say(c, x + long / 2 + 0.06, y, words, pos="right")


def step(c, p, q):
    c.arrow(p, q, color="muted", width=1.4)


@figure("a2-05-five-zooms", size=(W, H), aspect="equal", alt=ALT)
def zooms(c):
    c.view(0, W, 0, H)
    # a: the arm, 100 mm are 0.42 inches
    s = 0.0042
    a = Arm(c, (0.52, 1.98), s, up=92, fore=38)
    a.skin([a.fist()], upper=335, wide=(124, 118, 122, 104, 80), width=0.9)
    a.bones(width=0.5)
    a.triceps(32, REST, width=0.6, bow=6)
    a.biceps(54, WORK, ends=0.19, bow=16, width=0.6)
    a.cut(285)
    say(c, 0.02, H - 0.12, "(a)~muscle", pos="right")
    bar(c, 0.60, 1.64, 100 * s, "10 cm")
    # b: the bundle, 0.2 mm are 0.36 inches, a fibre is 0.055 mm wide
    k = 0.36 / 0.2
    at = np.array([2.72, 2.50])
    c.circle(at, 0.60, fill=SHADE, color="ink", width=1.0)
    rs = sh.rng("a2-05", "bundle", 1)
    for p in hexes(5, 0.063 * k):
        if np.hypot(*p) < 0.55:
            q = sh.blob(0.0275 * k, 0.0275 * k, rough=0.10, rs=rs, n=16)
            c.polygon(at + p + q, fill=WORK if abs(p[0] - 0.34) < 0.03 and abs(p[1]) < 0.03 else "white", color="ink", width=0.5)
    say(c, 2.06, H - 0.12, "(b)~bundle", pos="right")
    bar(c, 2.60, 1.64, 0.2 * k, "0.2 mm")
    # c: the fibre, 50 micrometres are 0.42 inches
    k = 0.42 / 50
    x0, x1, y, r = 3.92, 5.10, 2.52, 27.5 * k
    c.polygon([(x0 + 0.24, y - r), (x1, y - r), (x1, y + r), (x0 + 0.24, y + r)], fill=SHADE, color=None)
    for v in np.arange(x0 + 0.33, x1, 0.045):
        c.spline([(v, y - r), (v + 0.035, y), (v, y + r)], color=tint("accent", 0.45), width=0.6)
    for v in (y - r, y + r):
        c.segment((x0 + 0.24, v), (x1, v), color="ink", width=1.0)
    for v, m in ((4.40, 1), (4.86, 1), (4.62, -1)):
        c.polygon(np.array([v, y + m * (r - 0.03)]) + sh.blob(0.075, 0.026, rough=0, n=24), fill=tint("ink", 0.35), color="ink", width=0.5)
    c.polygon(np.array([x0 + 0.24, y]) + sh.blob(0.075, r, rough=0, n=40), fill="white", color="ink", width=0.9)
    for i, (u, v) in enumerate(((0, 0.0), (0.02, 0.10), (-0.02, -0.10), (0.02, -0.17), (0.0, 0.17), (-0.03, 0.05), (0.03, -0.05))):
        z = x0 + (0.02 if i == 0 else 0.10 + 0.5 * abs(u))
        c.rounded_rect(z, y + v - 0.018, x0 + 0.25 + u, y + v + 0.018, 0.012, fill=WORK if i == 0 else SHADE, color="ink", width=0.5)
    say(c, 3.76, H - 0.12, "(c)~fibre", pos="right")
    bar(c, 4.30, 1.64, 50 * k, r"50 \textmu m")
    # d: the myofibril, 2 micrometres are 0.42 inches; sarcomeres of 2.3 micrometres
    k = 0.21
    x0, y, r = 0.10, 0.80, 0.105 * 1.15
    n = 4
    for i in range(n):
        m = x0 + (i + 0.5) * 2.3 * k
        c.polygon([(m - 1.15 * k, y - r), (m + 1.15 * k, y - r), (m + 1.15 * k, y + r), (m - 1.15 * k, y + r)], fill="white", color=None)
        c.polygon([(m - 0.75 * k, y - r), (m + 0.75 * k, y - r), (m + 0.75 * k, y + r), (m - 0.75 * k, y + r)], fill=WORK, color=None)
    for i in range(n + 1):
        c.segment((x0 + i * 2.3 * k, y - r), (x0 + i * 2.3 * k, y + r), color="ink", width=1.2)
    for v in (y - r, y + r):
        c.segment((x0, v), (x0 + n * 2.3 * k, v), color="ink", width=1.0)
    say(c, 0.02, 1.32, "(d)~myofibril", pos="right")
    bar(c, 0.60, 0.14, 2 * k, r"2 \textmu m")
    # e: the sarcomere, 1 micrometre is 0.95 inches
    k = 0.95
    sarcomere(c, 3.92, 0.74, k, 2.3, 0.62, rows=4, end=2.6, width=1.3)
    say(c, 2.72, 1.32, "(e)~sarcomere", pos="right")
    bar(c, 3.92, 0.14, k, r"1 \textmu m")
    step(c, (1.62, 2.50), (2.02, 2.50))
    step(c, (3.40, 2.50), (3.80, 2.50))
    step(c, (2.14, 0.80), (2.62, 0.80))
