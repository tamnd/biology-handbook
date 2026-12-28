"""L5, Chapter 8, fig:l5-08-opening-plate (index.md). A flower pot tilted by a gloved hand, and the animals on the damp soil under it."""

import numpy as np

from _l5_08 import CLAY, CODE, DARK, FAINT, GREY, LIGHT, PALE, RED, SHADE, SOIL, centipede, closed, leaf, line, millipede, oval, put, slug, small_ant, springtail, w, woodlouse  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55
PIVOT, ANGLE = (4.02, 1.10), -42
pot = put(*PIVOT, 1.0, ANGLE)          # the pot stands on y = 0 and has its near lower corner at the origin


def the_pot(c):
    n = 40
    t = np.linspace(0, 2 * np.pi, n)
    disc = lambda x0, x1, y, r: np.stack([(x0 + x1) / 2 + (x1 - x0) / 2 * np.cos(t), y + r * np.sin(t)], axis=1)
    c.polygon(pot(disc(-2.02, 0.22, 1.42, 0.17)), fill=DARK, color="ink", width=1.0)
    for x, y, s, a in ((-1.30, 1.66, 0.62, 80), (-0.85, 1.72, 0.66, 45), (-0.35, 1.62, 0.55, 15)):
        q = pot([(x, y)])[0]
        leaf(c, q[0], q[1], s, a + ANGLE + 20, fill=LIGHT)
    front = np.linspace(np.pi, 2 * np.pi, 20)
    top = [(-0.9 + 1.12 * np.cos(a), 1.42 + 0.17 * np.sin(a)) for a in front]
    c.polygon(pot([(-1.62, 0.0), (-1.90, 1.12), (0.10, 1.12), (0.0, 0.0)]), fill=CLAY, color="ink", width=1.2)
    low = [(-0.9 + 1.12 * np.cos(a), 1.12 + 0.15 * np.sin(a)) for a in front[::-1]]
    c.polygon(pot(np.array(top + low)), fill=CLAY, color="ink", width=1.2)
    c.polygon(pot(disc(-1.62, 0.0, 0.0, 0.26)), fill=tint("accent", 0.45), color="ink", width=1.2)
    c.polygon(pot(disc(-1.50, -0.12, 0.0, 0.215)), fill=tint("accent", 0.55), color="ink", width=0.6)
    c.polygon(pot(disc(-0.91, -0.71, 0.0, 0.045)), fill="ink", color=None)


def the_hand(c):
    """A garden glove that holds the rim from above; the sleeve comes from the right."""
    c.polygon(np.array([(5.40, 3.60), (4.62, 3.60), (4.42, 3.36), (4.62, 3.05), (5.40, 3.18)]), fill=PALE, color="ink", width=1.1)
    for k, (dx, dy) in enumerate(((0.0, 0.0), (0.12, -0.13), (0.245, -0.25), (0.37, -0.36))):
        a = np.array([3.78, 3.30]) + (dx, dy)
        c.polygon(sh.tube(curve3(a + (0.42, 0.12), a + (0.05, 0.05), a + (-0.18, -0.16)), 0.17), fill="white", color="ink", width=1.1)
    c.polygon(closed((4.02, 3.46), (4.36, 3.52), (4.66, 3.44), (4.68, 3.12), (4.46, 2.92), (4.20, 2.94), (4.02, 3.14)), fill="white", color="ink", width=1.1)
    c.path([(4.56, 3.50), (4.62, 3.28), (4.56, 3.03)], color="ink", width=2.2)


def curve3(a, b, d, n=20):
    t = np.linspace(0, 1, n)[:, None]
    return (1 - t) ** 2 * a + 2 * t * (1 - t) * b + t**2 * d


@figure("l5-08-opening-plate", size=(W, H), aspect="equal",
        alt="A gloved hand at the right tilts a clay flower pot towards itself, so that the open side points to the left, away from the hand. On the dark damp soil where the pot "
            "stood are two grey woodlice, an orange centipede with long legs, a dark millipede in a curl, four white springtails, a row of five ants, and a slug with a line of "
            "slime.")
def plate(c):
    c.view(0, W, 0, H)
    c.polygon([(0.0, 0.0), (0.0, 1.72), (1.4, 1.86), (3.2, 1.84), (W, 1.66), (W, 0.0)], fill=FAINT, color=None)
    line(c, (0.0, 1.72), (1.4, 1.86), (3.2, 1.84), (W, 1.66), color="muted", width=0.8)
    rs = np.random.default_rng(8)
    for x, y in zip(rs.uniform(0.1, 5.2, 60), rs.uniform(0.08, 1.60, 60), strict=True):
        c.circle((x, y), rs.uniform(0.008, 0.02), fill="muted", color=None)
    c.polygon(oval(2.66, 0.98, 1.72, 0.74, n=140), fill=SOIL, color="ink", width=0.7)
    c.polygon(oval(2.66, 0.98, 1.60, 0.67, n=140), fill=tint("ink", 0.62), color=None)
    for a, b, s, ang in ((0.34, 1.52, 0.42, 20), (4.86, 0.38, 0.46, -30), (0.72, 0.20, 0.36, -12)):
        leaf(c, a, b, s, ang)
    # the slug with its line of slime
    line(c, (3.86, 0.62), (3.60, 0.50), (3.30, 0.56), (3.02, 0.47), color="white", width=5.0)
    slug(c, put(2.72, 0.42, 0.70, flip=True), 0.9)
    # the rest
    centipede(c, 1.74, 1.40, 0.92, color="accent", n=15, wide=0.045, angle=172)
    millipede(c, [(3.02, 1.24), (3.20, 1.36), (3.40, 1.26), (3.40, 1.04), (3.18, 0.94), (2.96, 1.02), (2.86, 1.16)], 0.085)
    woodlouse(c, 2.50, 1.10, 0.44, front=DARK, back=DARK, edge="white", width=0.4, angle=200)
    woodlouse(c, 1.98, 0.84, 0.40, front=DARK, back=DARK, edge="white", width=0.4, angle=150)
    for x, y, a in ((2.62, 0.78, 10), (3.52, 0.78, 170), (2.90, 0.72, -15), (2.42, 1.44, 25)):
        springtail(c, put(x, y, 0.17, a), 0.6)
    for k in range(5):
        small_ant(c, put(1.52 - 0.30 * k, 0.92 - 0.085 * k + 0.02 * (k % 2), 0.25, 8, flip=True), 0.8)
    the_pot(c)
    the_hand(c)
