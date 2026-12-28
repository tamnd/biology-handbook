"""A1, Chapter 8, fig:a1-08-three-crowns (section 7). Three animals with a lophophore, cut open. Not to one scale."""

import math

import numpy as np

from _a1_08 import FAINT, curve, head, lead, say, valve_side, w
from _layers import INNER, sheet
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.5
TENT = "ink"


def gut(c, pts, wide=0.11):
    p = curve(pts, 80)
    sheet(c, p, wide, fill=INNER, cells=0.055)
    c.path(p, color="white", width=2.0)


def flow(c, p, q):
    c.arrow(p, q, color="series1", width=1.8)


def lamp(c):
    x, y, s = 1.10, 1.98, 1.36
    c.path([(0.10, y - 0.05), (0.28, y), (0.50, y)], color="ink", width=5.0)
    c.path([(0.10, y - 0.05), (0.28, y), (0.50, y)], color="white", width=3.2)
    for m, high in ((1, 0.27), (-1, 0.36)):
        o = valve_side(m, high, s)
        i = valve_side(m, high * 0.84, s * 0.94)
        a = math.radians(7 * m)
        r = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
        q = np.vstack([o, i[::-1]]) + [0.46 * s, 0]
        c.polygon(q @ r.T + [x - 0.46 * s, y], fill=tint("muted", 0.72), color="ink", width=0.8)
    arm = curve([(x - 0.12, y - 0.02), (x + 0.10, y + 0.17), (x + 0.38, y + 0.11), (x + 0.44, y - 0.04), (x + 0.34, y - 0.20), (x + 0.08, y - 0.22), (x - 0.06, y - 0.14)], 60)
    nr = sh.normals(arm)
    for k in range(4, 58, 3):
        c.path([arm[k], arm[k] - nr[k] * 0.105], color=TENT, width=0.9)
    c.path(arm, color="ink", width=3.4)
    c.path(arm, color="white", width=1.8)
    gut(c, [(x - 0.14, y - 0.02), (x - 0.27, y + 0.06), (x - 0.38, y + 0.02), (x - 0.40, y - 0.10)], 0.10)
    flow(c, (x + 1.02, y + 0.04), (x + 0.66, y + 0.04))
    say(c, 0.02, y + 0.42, "stalk", pos="right")
    lead(c, (0.20, y + 0.33), (0.24, y + 0.05))
    say(c, x + 0.10, y + 0.74, "tentacles")
    lead(c, (x + 0.20, y + 0.63), (x + 0.24, y + 0.10))
    say(c, x - 0.30, y - 0.76, "gut")
    lead(c, (x - 0.30, y - 0.66), (x - 0.38, y - 0.12))


def moss(c):
    x, y = 2.86, 1.42
    c.polygon([(x - 0.40, y - 0.62), (x + 0.40, y - 0.62), (x + 0.40, y + 0.30), (x + 0.16, y + 0.30), (x + 0.16, y + 0.24), (x - 0.16, y + 0.24), (x - 0.16, y + 0.30), (x - 0.40, y + 0.30)], fill=FAINT, color="ink", width=1.0)
    c.polygon([(x - 0.12, y + 0.0), (x + 0.12, y + 0.0), (x + 0.13, y + 0.66), (x - 0.13, y + 0.66)], fill="white", color="ink", width=0.7)
    c.polygon([(x - 0.24, y - 0.52), (x + 0.24, y - 0.52), (x + 0.24, y + 0.16), (x - 0.24, y + 0.16)], fill="white", color="ink", width=0.5)
    c.polygon([(x - 0.115, y + 0.0), (x + 0.115, y + 0.0), (x + 0.125, y + 0.30), (x - 0.12, y + 0.30)], fill="white", color=None)
    gut(c, [(x - 0.02, y + 0.72), (x - 0.06, y + 0.30), (x - 0.12, y - 0.15), (x - 0.06, y - 0.40), (x + 0.06, y - 0.38), (x + 0.10, y - 0.10), (x + 0.09, y + 0.30), (x + 0.17, y + 0.60)], 0.085)
    for a in np.linspace(48, 132, 8):
        t = math.radians(a)
        c.spline([(x - 0.02 + 0.10 * math.cos(t), y + 0.74), (x - 0.02 + 0.42 * math.cos(t), y + 0.98), (x - 0.02 + 0.62 * math.cos(t), y + 1.24)], color=TENT, width=1.4, cap="round")
    flow(c, (x - 0.02, y + 1.60), (x - 0.02, y + 1.30))
    say(c, x + 0.02, y - 0.76, "box")
    say(c, x + 0.30, y + 0.62, "waste", pos="right")
    lead(c, (x + 0.29, y + 0.62), (x + 0.20, y + 0.60))


def horseshoe(c):
    x, y = 4.52, 1.35
    c.polygon([(x - 0.16, 0.62), (x + 0.16, 0.62), (x + 0.16, 2.18), (x - 0.16, 2.18)], fill=FAINT, color="ink", width=1.0)
    c.polygon(sh.spline([(x - 0.11, 2.36), (x - 0.115, 1.5), (x - 0.13, 0.95), (x - 0.10, 0.74), (x, 0.69), (x + 0.10, 0.74), (x + 0.13, 0.95), (x + 0.115, 1.5), (x + 0.11, 2.36)], 8), fill="white", color="ink", width=0.8)
    gut(c, [(x - 0.03, 2.40), (x - 0.055, 1.9), (x - 0.055, 1.2), (x - 0.045, 0.86), (x + 0.03, 0.82), (x + 0.055, 1.0), (x + 0.055, 1.6), (x + 0.075, 2.12), (x + 0.15, 2.30)], 0.07)
    for a in np.linspace(35, 145, 13):
        t = math.radians(a)
        c.spline([(x + 0.13 * math.cos(t) * 1.2, 2.42), (x + 0.32 * math.cos(t), 2.62), (x + 0.50 * math.cos(t), 2.82)], color=TENT, width=1.2, cap="round")
    flow(c, (x, 3.12), (x, 2.86))
    say(c, x + 0.24, 1.30, "tube", pos="right")
    lead(c, (x + 0.22, 1.30), (x + 0.15, 1.30))


@figure("a1-08-three-crowns", size=(W, H), aspect="equal",
        alt="Three panels, each with an animal cut open. Panel a, a lamp shell from the side: two valves, a stalk, a looped arm with a fringe of tentacles, and a "
            "small gut at the rear. Panel b, a moss animal: a box with a crown of tentacles above it and a gut bent like a U, with the rear opening outside the "
            "crown. Panel c, a horseshoe worm in a tube: a crown seen from the side, a long body, and a gut that runs down and up again. An arrow in each panel "
            "shows the water that comes to the crown.")
def crowns(c):
    c.view(0, W, 0, H)
    for x, words in ((1.05, "(a) lamp shell"), (2.84, "(b) moss animal"), (4.48, "(c) horseshoe worm")):
        head(c, x, H - 0.12, words)
    lamp(c)
    moss(c)
    horseshoe(c)
    c.arrow((0.10, 0.18), (0.42, 0.18), color="series1", width=1.8)
    say(c, 0.50, 0.18, "water", pos="right")
    sheet(c, [(1.60, 0.18), (1.95, 0.18)], 0.12, fill=INNER, cells=0.055)
    say(c, 2.04, 0.18, "gut, inner layer", pos="right")
