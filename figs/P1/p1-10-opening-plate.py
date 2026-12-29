"""P1, Chapter 10, fig:p1-10-opening-plate (index.md). A pumpkin vine at sunrise with a male and a female flower."""

import math

import numpy as np

from _p1_10 import CREAM, FAINT, LEAF, PALE, PETAL, YOUNG, bee, curve, grain, line, lobed_leaf, loop, oval, put, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.05
SOIL = tint("membrane", 0.62)
VEIN = "#B8820F"
SUN = "#FAE3B4"


def star(r, turn=90.0, tip=1.0, valley=0.60, squash=1.0):
    """The open flower from the front: five broad pointed lobes."""
    t = np.linspace(0, 2 * math.pi, 200, endpoint=False)
    k = np.abs(np.angle(np.exp(1j * 5 * (t - math.radians(turn))))) / math.pi
    rad = r * (valley + (tip - valley) * (1 - k) ** 1.15)
    return np.stack([rad * np.cos(t), squash * rad * np.sin(t)], axis=1)


@figure("p1-10-opening-plate", size=(W, H), aspect="equal",
        alt="A garden bed in the first light. A pumpkin vine with broad lobed leaves lies on the soil. At the left a wide yellow flower with five points stands on a long thin "
            "stalk, and in its throat is one rod. At the right a second yellow flower stands on a short stalk, with a small green ball below its petals. A bee with yellow dust on "
            "its body flies from the left flower to the right one. The sun stands low behind a fence.")
def plate(c):
    c.view(0, W, 0, H)
    # the low sun and the fence
    c.circle((3.02, 1.62), 0.36, fill=SUN, color=None)
    for r in (0.45, 0.54):
        c.arc((3.02, 1.62), r, 15, 165, color="#F0CC80", width=1.0)
    for k in range(18):
        x = 0.02 + k * 0.30
        c.polygon([(x, 0.70), (x + 0.15, 0.70), (x + 0.15, 1.58), (x + 0.075, 1.68), (x, 1.58)], fill="white", color="muted", width=0.6)
    for y in (0.95, 1.38):
        c.polygon([(0, y), (W, y), (W, y + 0.09), (0, y + 0.09)], fill=FAINT, color="muted", width=0.6)
    # the bed
    top = curve([(0, 0.66), (1.2, 0.74), (2.6, 0.66), (4.0, 0.74), (W, 0.68)], 80)
    c.polygon(np.vstack([top, [(W, 0), (0, 0)]]), fill=SOIL, color=None)
    c.path(top, color="ink", width=0.8)
    rs = sh.rng(4)
    for _ in range(34):
        x, y = rs.uniform(0.1, W - 0.1), rs.uniform(0.05, 0.5)
        c.path([(x, y), (x + 0.05, y + 0.012)], color=tint("membrane", 0.2), width=0.7)
    vine = curve([(0.0, 0.40), (0.8, 0.52), (1.7, 0.40), (2.7, 0.52), (3.7, 0.42), (4.6, 0.50), (W, 0.38)], 200)
    # stalks of the leaves that stand behind the flowers
    for foot, at, r, a, fill in ((62, (2.18, 0.98), 0.46, 95, YOUNG), (100, (3.16, 0.88), 0.40, 80, YOUNG), (185, (4.98, 0.98), 0.42, 100, YOUNG), (8, (0.24, 0.92), 0.40, 100, YOUNG)):
        e = np.array(at) - 0.18 * r * np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        line(c, vine[foot], (vine[foot] + e) / 2 + (0.03, 0), e, color="plastid", width=2.2)
        lobed_leaf(c, *at, r, a, fill=fill)
    c.path(vine, color="ink", width=5.4)
    c.path(vine, color="plastid", width=4.0)
    # a tendril
    t = np.linspace(0, 1, 90)
    r = 0.11 * (1 - 0.7 * t)
    coil = np.stack([2.80 + r * np.cos(6 * math.pi * t - 1.6), 0.78 + 0.0 * t + r * np.sin(6 * math.pi * t - 1.6)], axis=1)
    c.path(np.vstack([curve([vine[106], (2.86, 0.58), coil[0]], 20), coil]), color="plastid", width=1.2)
    # the male flower: a long thin stalk, open to the reader
    x, y = 1.12, 2.06
    line(c, vine[42], (1.22, 0.95), (1.08, 1.40), (1.12, 1.80), color="ink", width=4.0)
    line(c, vine[42], (1.22, 0.95), (1.08, 1.40), (1.12, 1.80), color="plastid", width=2.8)
    q = put(x, y)
    c.polygon(q(star(0.84)), fill=PETAL, color="ink", width=1.1)
    for k in range(5):
        a = math.radians(90 + 72 * k)
        b = a + math.radians(36)
        c.path(q([(0.24 * math.cos(a), 0.24 * math.sin(a)), (0.74 * math.cos(a), 0.74 * math.sin(a))]), color=VEIN, width=0.8)
        c.path(q([(0.26 * math.cos(b), 0.26 * math.sin(b)), (0.48 * math.cos(b), 0.48 * math.sin(b))]), color="ink", width=0.7)
    c.polygon(oval(x, y, 0.25, 0.25), fill="#DDA024", color="ink", width=0.7)
    c.polygon(sh.place(sh.capsule(0.42, 0.15), (x, y + 0.03), 90), fill=CREAM, color="ink", width=0.9)
    for _ in range(26):
        grain(c, x + rs.uniform(-0.055, 0.055), y + rs.uniform(-0.12, 0.20), 0.013, width=0.2)
    # the female flower: a short stalk, a green ball, the petals above it
    x, y = 4.24, 1.10
    line(c, vine[160], (4.20, 0.62), (4.24, 0.80), color="ink", width=5.4)
    line(c, vine[160], (4.20, 0.62), (4.24, 0.80), color="plastid", width=4.0)
    c.path(vine[140:180], color="plastid", width=4.0)
    q = put(x, y + 0.27)
    back = [(-0.10, 0.0), (-0.24, 0.40), (-0.52, 0.72), (-0.30, 0.78), (-0.16, 1.00), (0.02, 0.82), (0.26, 1.02), (0.34, 0.76), (0.56, 0.68), (0.24, 0.38), (0.10, 0.0)]
    c.polygon(q(back), fill="#E3B23C", color="ink", width=0.9)
    for u in (-0.07, 0.0, 0.07):
        c.polygon(q(sh.blob(0.055, 0.085, 0) + (u, 0.50)), fill=YOUNG, color="ink", width=0.7)
    front = np.vstack([curve([(-0.10, 0.0), (-0.20, 0.32), (-0.52, 0.72)], 20), curve([(-0.52, 0.72), (-0.30, 0.50), (-0.20, 0.42)], 12), curve([(-0.20, 0.42), (-0.10, 0.52), (-0.02, 0.66)], 12),
                       curve([(-0.02, 0.66), (0.10, 0.50), (0.22, 0.42)], 12), curve([(0.22, 0.42), (0.36, 0.52), (0.56, 0.68)], 12), curve([(0.56, 0.68), (0.20, 0.32), (0.10, 0.0)], 20)])
    c.polygon(q(front), fill=PETAL, color="ink", width=1.1)
    for a, b in (((-0.04, 0.05), (-0.30, 0.50)), ((0.0, 0.05), (-0.02, 0.56)), ((0.04, 0.05), (0.33, 0.48))):
        c.spline(q([a, ((a[0] + b[0]) / 2 * 0.70, (a[1] + b[1]) / 2), b]), color=VEIN, width=0.8)
    c.polygon(oval(x, y, 0.27, 0.25), fill=LEAF, color="ink", width=1.1)
    for u in (-0.15, 0.0, 0.15):
        c.spline([(x + u * 0.5, y + 0.22), (x + u, y), (x + u * 0.5, y - 0.22)], color="plastid", width=0.8)
    for u in (-0.13, 0.0, 0.13):
        c.polygon(sh.place(loop([(0, 0), (0.035, 0.10), (0, 0.20), (-0.035, 0.10)]), (x + 0.6 * u, y + 0.25), -u * 200), fill=YOUNG, color="ink", width=0.7)
    # leaves in front
    lobed_leaf(c, 1.72, 0.52, 0.40, 60)
    lobed_leaf(c, 3.52, 0.42, 0.36, 110)
    # the bee, drawn too large
    bee(c, 2.66, 2.44, 0.62, angle=-8)
    for a, b in ((2.20, 2.50), (2.02, 2.49)):
        c.path([(a, b), (a - 0.10, b - 0.01)], color="muted", width=0.9)
