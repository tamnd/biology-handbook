"""A1, Chapter 14, fig:a1-14-fin-to-limb (04-from-fin-to-limb.md). Three front limbs with the shoulder at the top: salmon, Tiktaalik, salamander."""

import math

import numpy as np

from _a1_14 import CLEAR, CODE, DIGIT, MANY, ONE, SKIN, TWO, bone, curve, fill_of, lead, oval, say, w  # noqa: F401
from _layers import within
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.5


def rays(c, pairs, skin):
    """Fin rays from p towards q; each ends inside the outline of the fin."""
    skin = sh.offset(np.asarray(skin), -0.05)
    for p, q in pairs:
        for t in np.linspace(1, 0.2, 33):
            if within([p + t * (q - p)], skin)[0]:
                q = p + t * (q - p)
                break
        c.path([p, q], color="muted", width=1.0)


def small(c, x, y, a, b=0.0, turn=0.0, color=MANY):
    c.polygon(oval(x, y, a, b, n=24, turn=turn), fill=fill_of(color), color="ink", width=0.6)


def salmon(c, x):
    skin = curve([(x - 0.28, 3.15), (x - 0.5, 2.4), (x - 0.62, 1.55), (x - 0.42, 1.02), (x - 0.05, 0.86), (x + 0.32, 1.1), (x + 0.42, 1.8), (x + 0.36, 2.5), (x + 0.28, 3.15)])
    c.polygon(skin, fill=CLEAR, color="ink", width=0.8)
    pairs = []
    for k in range(13):
        t = k / 12
        a = math.radians(-112 + 38 * t)
        p = np.array([x - 0.2 + 0.4 * t, 2.62 + 0.04 * math.sin(math.pi * t)])
        long = 1.62 + 0.18 * math.sin(math.pi * (0.15 + 0.75 * t)) - 0.42 * t
        pairs.append((p, p + long * np.array([math.cos(a), math.sin(a)])))
    rays(c, pairs, skin)
    for k in range(4):
        small(c, x - 0.19 + 0.127 * k, 2.86, 0.052, 0.12)
    for k in range(5):
        small(c, x - 0.2 + 0.1 * k, 2.67, 0.036, 0.04)
    return x


def tiktaalik(c, x):
    skin = curve([(x - 0.3, 3.15), (x - 0.5, 2.5), (x - 0.66, 1.75), (x - 0.5, 1.05), (x, 0.84), (x + 0.5, 1.05), (x + 0.66, 1.75), (x + 0.5, 2.5), (x + 0.3, 3.15)])
    c.polygon(skin, fill=CLEAR, color="ink", width=0.8)
    pairs = []
    for k in range(17):
        a = math.radians(-164 + 148 * k / 16)
        p = np.array([x, 1.78]) + np.array([0.36 * math.cos(a), 0.4 * math.sin(a)])
        q = np.array([x, 1.68]) + np.array([0.6 * math.cos(a), 0.78 * math.sin(a)])
        pairs.append((p, q))
    for d in (-1, 1):
        for y in (2.45, 2.27, 2.09):
            pairs.append((np.array([x + 0.23 * d, y]), np.array([x + (0.5 + 0.35 * (2.45 - y) / 0.9) * d, y - 0.28])))
    rays(c, pairs, skin)
    bone(c, (x, 3.02), (x, 2.55), 0.17, ONE)
    bone(c, (x - 0.1, 2.44), (x - 0.13, 2.04), 0.12, TWO)
    bone(c, (x + 0.1, 2.44), (x + 0.12, 2.1), 0.1, TWO)
    for u, v in ((-0.17, 1.9), (-0.04, 1.92), (0.12, 1.96), (-0.24, 1.73), (-0.1, 1.74), (0.04, 1.76), (0.19, 1.79), (-0.18, 1.56), (-0.03, 1.57), (0.12, 1.6), (0.25, 1.62), (-0.08, 1.4), (0.07, 1.41)):
        small(c, x + u, v, 0.056, 0.068)


def salamander(c, x):
    tips = [(-0.5, 1.02), (-0.18, 0.82), (0.16, 0.82), (0.48, 1.02)]
    arm = curve([(x, 3.35), (x, 2.75), (x, 2.3), (x, 1.75)])
    parts = [sh.tube(arm, np.interp(np.linspace(0, 1, len(arm)), [0, 0.5, 0.8, 1], [0.42, 0.36, 0.46, 0.6])), oval(x, 1.68, 0.33, 0.22)]
    parts += [sh.tube([(x - 0.2 + 0.135 * k, 1.66), (x + u, v)], 0.15) for k, (u, v) in enumerate(tips)]
    skin = np.array(sh.union(parts, grain=0.012))
    skin[:, 1] = np.minimum(skin[:, 1], 3.15)
    c.polygon(skin, fill=SKIN, color="ink", width=0.8)
    bone(c, (x, 3.02), (x, 2.55), 0.13, ONE)
    bone(c, (x - 0.08, 2.44), (x - 0.1, 2.0), 0.09, TWO)
    bone(c, (x + 0.08, 2.44), (x + 0.1, 2.0), 0.09, TWO)
    for u, v in ((-0.14, 1.86), (0.0, 1.87), (0.14, 1.86), (-0.2, 1.72), (-0.07, 1.73), (0.07, 1.73), (0.2, 1.72)):
        small(c, x + u, v, 0.056, 0.055)
    for k in range(4):
        base = np.array([x - 0.2 + 0.135 * k, 1.63])
        tip = np.array([x + tips[k][0] * 0.96, tips[k][1] + 0.04])
        cuts = [0.0, 0.42, 0.74, 1.0]
        for a, b in zip(cuts[:-1], cuts[1:], strict=True):
            bone(c, base + (tip - base) * (a + 0.02), base + (tip - base) * (b - 0.03), 0.05, DIGIT, width=0.5)


@figure("a1-14-fin-to-limb", size=(W, H), aspect="equal",
        alt="Three front limbs side by side with the shoulder at the top, in the same four colours. Left, the fin of a salmon: a row of several small bones and a wide fan of rays. Middle,"
            " the fin of Tiktaalik, a fossil fish: one bone, then two, then many small bones, with a fan of rays round them. Right, the leg of a salamander: one bone, two bones, small wrist"
            " bones and four digits, with no rays.")
def fin_to_limb(c):
    c.view(0, W, 0, H)
    a, b, d = 0.72, 2.45, 4.35
    salmon(c, a)
    tiktaalik(c, b)
    salamander(c, d)
    say(c, a, 0.5, "salmon")
    say(c, b, 0.5, ["\\textit{Tiktaalik},", "about 375 million years ago"])
    say(c, d, 0.5, "salamander")
    x = 3.45
    for y, t, p, q in ((2.79, "one", (b + 0.1, 2.79), (d - 0.08, 2.79)), (2.26, "two", (b + 0.16, 2.26), (d - 0.13, 2.26)), (1.79, "many", (b + 0.25, 1.79), (d - 0.2, 1.79)), (1.12, "digits", None, (d - 0.42, 1.12)), (1.42, "rays", (b + 0.5, 1.42), None)):
        say(c, x, y, t)
        if p is not None:
            lead(c, (x - 0.24, y), p)
        if q is not None:
            lead(c, (x + 0.24 + 0.01 * (len(t) > 4), y), q)
    say(c, 1.52, 2.86, "many")
    lead(c, (1.32, 2.86), (a + 0.24, 2.86))
    say(c, 1.48, 1.42, "rays")
    lead(c, (1.23, 1.42), (a + 0.3, 1.5))
    lead(c, (1.73, 1.42), (b - 0.46, 1.42))
