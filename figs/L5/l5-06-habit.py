"""L5, Chapter 6, fig:l5-06-habit (01-the-whole-tree-first.md). Four growth habits and four outlines of a crown. The rules for the
habits are those of refs anbghabit; the tiers are those of Terminalia catappa in refs proseaterminalia."""

import numpy as np

from _l5_06 import BROWN, CODE, GREEN, LEAF, Leaf, crown, dome, head, narrow, person, say, tiers, trunk, umbrella, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55
X = (0.78, 2.03, 3.28, 4.55)
TOP, LOW = 2.12, 0.27


def rice(c, x, y):
    rs = sh.rng("rice")
    for k, a in enumerate(np.linspace(-1, 1, 9)):
        p = sh.spline([(x + 0.03 * a, y), (x + 0.16 * a, y + 0.45), (x + 0.42 * a, y + 0.78 - 0.28 * abs(a))], 10)
        c.path(p, color=GREEN, width=1.7 if k % 2 else 1.3)
    for a in (-0.75, -0.25, 0.3, 0.8):
        p = sh.spline([(x + 0.02 * a, y), (x + 0.10 * a, y + 0.62), (x + 0.26 * a, y + 0.98), (x + 0.42 * a, y + 0.88), (x + 0.47 * a, y + 0.72)], 10)
        c.path(p, color=tint(BROWN, 0.2), width=0.9)
        for q in p[22::2]:
            c.polygon(sh.blob(0.021, 0.032, rough=0, n=10) + q + [0.012 * rs.uniform(-1, 1), 0], fill=tint(BROWN, 0.45), color="ink", width=0.35)


def shrub(c, x, y):
    for a in (-0.30, -0.16, -0.02, 0.13, 0.29):
        c.path(sh.spline([(x + 0.25 * a, y), (x + 0.7 * a, y + 0.3), (x + 1.2 * a, y + 0.62)], 8), color="ink", width=2.4)
        c.path(sh.spline([(x + 0.25 * a, y), (x + 0.7 * a, y + 0.3), (x + 1.2 * a, y + 0.62)], 8), color=tint(BROWN, 0.45), width=1.5)
    crown(c, [(x - 0.28, y + 0.55, 0.22, 0.2), (x + 0.28, y + 0.55, 0.22, 0.2), (x, y + 0.6, 0.3, 0.22), (x - 0.12, y + 0.76, 0.22, 0.16), (x + 0.15, y + 0.74, 0.22, 0.16)],
          "shrub", dabs=30)


def climber(c, x, y):
    c.polygon([(x - 0.035, y), (x + 0.035, y), (x + 0.035, y + 1.08), (x - 0.035, y + 1.08)], fill=tint(BROWN, 0.72), color="ink", width=0.7)
    t = np.linspace(0, 1, 140)
    px = x + 0.085 * np.sin(2 * np.pi * 3.5 * t) + 0.16 * (1 - t) ** 12
    py = y + 1.03 * t
    front = np.cos(2 * np.pi * 3.5 * t) > 0
    run = []
    for k in range(len(t)):
        if front[k] or abs(px[k] - x) > 0.036:
            run.append((px[k], py[k]))
        if (not (front[k] or abs(px[k] - x) > 0.036) or k == len(t) - 1) and len(run) > 1:
            c.path(run, color=GREEN, width=2.0)
            run = []
    for k, s in enumerate((np.arange(1, 7) + 0.5) / 7):
        z = -1 if k % 2 == 0 else 1
        q = np.array([x + z * 0.085, y + 1.03 * s])
        c.path([q, q + [z * 0.08, 0.03]], color=GREEN, width=0.9)
        Leaf(q + [z * 0.07, 0.03], 20 if z > 0 else 160, 0.2, 0.17, at=0.33, blunt=0.55).draw(c, width=0.6, rib=0.45)


def roundtree(c, x, y):
    dome(c, x, y, 1.12, "tree", wide=0.37, low=0.36)


@figure("l5-06-habit", size=(W, H), aspect="equal",
        alt="Upper row, four growth habits: a herb, drawn as a tuft of rice with nodding ears; a shrub with several stems; a climber that winds round a pole;"
            " a tree with one trunk. Lower row, four outlines of crowns, each with a person: tiers, umbrella, dome, and narrow on a tall bare trunk.")
def plate(c):
    c.view(0, W, 0, H)
    say(c, 0.02, H - 0.09, "four growth habits", pos="right", color="accent")
    say(c, 0.02, 1.66, "four outlines", pos="right", color="accent")
    for x, f, name in zip(X, (rice, shrub, climber, roundtree), ("herb", "shrub", "climber", "tree")):
        c.segment((x - 0.52, TOP), (x + 0.52, TOP), color="muted", width=0.8)
        f(c, x, TOP)
        say(c, x, TOP - 0.13, name)
    for x, name in zip(X, ("tiers", "umbrella", "dome", "narrow")):
        c.segment((x - 0.58, LOW), (x + 0.58, LOW), color="muted", width=0.8)
        say(c, x, LOW - 0.13, name)
    tiers(c, X[0], LOW, 1.2, "t")
    umbrella(c, X[1], LOW, 1.2, "u", wide=0.44)
    dome(c, X[2], LOW, 1.2, "d", wide=0.42)
    narrow(c, X[3], LOW, 1.32, "n")
    for x, d, h in zip(X, (-0.40, -0.40, -0.44, -0.30), (0.17, 0.17, 0.17, 0.11)):
        person(c, x + d, LOW, h)
