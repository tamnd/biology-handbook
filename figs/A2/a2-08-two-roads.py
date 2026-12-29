"""A2, Chapter 8, fig:a2-08-two-roads (section 1). The test of 1902 in outline, and the two ways out of the pancreas."""

import numpy as np

from _a2_08 import GREY, PALE, PANCREAS, ROSE, SHADE, lead, organ, oval, say, vessel, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.75


def drop(c, x, y, s=0.055, fill="white"):
    c.polygon(sh.spline([(x, y + 1.7 * s), (x + 0.75 * s, y + 0.2 * s), (x, y - s), (x - 0.75 * s, y + 0.2 * s)], 8, closed=True), fill=fill, color="ink", width=0.8)


def wedge(c, x, y, r0, r1, a0, a1, fill, seed):
    """A cell of a ring, with its nucleus near the outer side."""
    a = np.radians(np.linspace(a0, a1, 9))
    c.polygon(np.vstack([np.stack([x + r1 * np.cos(a), y + r1 * np.sin(a)], axis=1), np.stack([x + r0 * np.cos(a[::-1]), y + r0 * np.sin(a[::-1])], axis=1)]), fill=fill, color="ink", width=0.8)
    m = np.radians((a0 + a1) / 2)
    q = r0 + 0.66 * (r1 - r0)
    c.circle((x + q * np.cos(m), y + q * np.sin(m)), 0.045, fill=GREY, color=None, n=20)


def test(c):
    say(c, 0.02, H - 0.11, "(a)~the nerve is cut", pos="right")
    # the loop of gut with a thread at each end
    p = sh.spline([(0.22, 1.35), (0.34, 1.02), (0.68, 0.86), (1.02, 1.02), (1.14, 1.35)], 16)
    nr = sh.normals(p) * 0.15
    c.polygon(np.vstack([p + nr, (p - nr)[::-1]]), fill=ROSE, color="ink", width=1.0)
    c.polygon(np.vstack([p[6:-6] + nr[6:-6] * 0.55, (p[6:-6] - nr[6:-6] * 0.55)[::-1]]), fill="white", color=None)
    for q in (p[1], p[-2]):
        c.segment((q[0] - 0.20, q[1] - 0.02), (q[0] + 0.20, q[1] - 0.02), color="ink", width=2.2)
    say(c, 0.68, 0.855, "acid")
    say(c, 0.68, 0.50, "tied loop of gut")
    # the nerve with its gap
    c.spline([(0.68, 2.32), (0.66, 2.10), (0.70, 1.90)], color="ink", width=1.8)
    c.spline([(0.68, 1.58), (0.66, 1.34), (0.68, 1.06)], color="ink", width=1.8)
    for d in (1, -1):
        c.segment((0.62, 1.74 - 0.06 * d), (0.76, 1.74 + 0.06 * d), color="ink", width=1.6)
    say(c, 0.60, 2.14, "nerve", pos="left")
    # the vessel to the pancreas
    vessel(c, [(1.20, 0.86), (1.50, 0.98), (1.68, 1.30), (1.80, 1.78)], 0.13)
    for x, y in ((1.26, 0.88), (1.42, 0.94), (1.56, 1.09), (1.68, 1.30), (1.74, 1.54)):
        c.circle((x, y), 0.025, fill="ink", color=None, n=14)
    say(c, 1.72, 1.04, "blood", pos="right")
    organ(c, PANCREAS, 1.86, 1.92, 1.05, fill=PALE)
    c.path([(1.42, 1.92), (1.84, 1.95), (2.30, 2.01)], color="ink", width=1.0)
    c.path([(1.42, 1.92), (1.30, 1.84)], color="ink", width=2.4)
    for k in range(3):
        drop(c, 1.25, 1.73 - 0.125 * k, 0.036)
    say(c, 1.86, 2.27, "pancreas")


def ways(c):
    say(c, 2.80, H - 0.11, "(b)~two ways out of one gland", pos="right")
    x, y = 3.32, 1.62
    for a in range(-60, 240, 50):
        wedge(c, x, y, 0.16, 0.46, a, a + 50, PALE, a)
    wall = np.radians(-60), np.radians(-120)
    for a in wall:
        q = (x + 0.46 * np.cos(a), y + 0.46 * np.sin(a))
        c.path([(x + 0.16 * np.cos(a), y + 0.16 * np.sin(a)), (x + np.sign(np.cos(a)) * 0.10, y - 0.40), (x + np.sign(np.cos(a)) * 0.10, 0.62)], color="ink", width=1.2)
        lead(c, q, q)
    for u, v in ((0.0, 0.04), (0.02, -0.24), (-0.02, -0.52), (0.01, -0.80)):
        drop(c, x + u, y + v, 0.045)
    say(c, x, 0.42, "juice, by a duct")
    say(c, x, 2.24, "ring of cells")
    # the islet on its vessel
    x, y = 4.60, 1.68
    vessel(c, [(4.02, 1.06), (4.40, 1.12), (4.80, 1.04), (5.24, 1.10)], 0.20)
    c.polygon(oval(x, y, 0.45, 0.42), fill=ROSE, color="ink", width=0.9)
    spots = [(0.0, 0.0)] + [(0.26 * np.cos(t), 0.25 * np.sin(t)) for t in np.radians(np.arange(6) * 60 + 30)]
    for u, v in spots:
        c.circle((x + u, y + v), 0.13, fill=SHADE, color="ink", width=0.7, n=28)
        c.circle((x + u, y + v), 0.045, fill=GREY, color=None, n=18)
    for u, v in ((4.42, 1.22), (4.62, 1.20), (4.80, 1.19), (4.50, 1.10), (4.74, 1.06), (4.94, 1.08), (5.10, 1.08)):
        c.circle((u, v), 0.027, fill="accent", color=None, n=14)
    c.arrow((4.72, 0.86), (5.20, 0.88), color="ink", width=1.2)
    say(c, 4.60, 0.42, "hormone, by the blood")
    say(c, x, 2.24, "islet")


@figure("a2-08-two-roads", size=(W, H - 0.26), aspect="equal",
        alt="Two panels. Panel a: a loop of gut, tied at both ends, with acid in it. A nerve above it is cut, and a cross marks the gap. A blood vessel leads "
            "from the loop to the pancreas, with small dots in it. Three drops fall from the duct of the pancreas. Panel b: on the left a ring of cells stands "
            "round a hollow that opens into a duct with drops of juice. On the right a ball of cells lies on a blood vessel with dots of hormone.")
def roads(c):
    c.view(0, W, 0.26, H)
    test(c)
    c.segment((2.66, 0.34), (2.66, H - 0.05), color="muted", width=0.6)
    ways(c)
