"""A2, Chapter 13, fig:a2-13-window (section 1). The opening in St. Martin's side, cut open and seen from the front. Drawn after the words of Beaumont's book."""

import numpy as np

from _a2_13 import BONE, GUT, JUICE, LINING, MEAT, SKIN, lead, line, oval, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.2
HOLE = (2.02, 2.34)


@figure("a2-13-window", size=(W, H), aspect="equal",
        alt="The left side of the body wall and the stomach, cut open. The skin and the ribs are at the right, the stomach as a bag with folds at the left. At one "
            "place the wall of the stomach is joined to the skin, and a hole leads from the outside into the stomach. A flap of lining hangs over the hole on the "
            "inside. A string comes in through the hole and holds a piece of beef in a pool of clear juice.")
def window(c):
    c.view(0, W, 0, H)
    h0, h1 = HOLE
    x0, x1 = 3.52, 3.96
    # the body wall
    side = lambda x: sh.spline([(x - 0.16, 3.16), (x - 0.02, 2.5), (x + 0.02, 1.7), (x - 0.04, 0.9), (x - 0.14, 0.06)], 12)
    c.polygon(np.vstack([side(x0), side(x1)[::-1]]), fill=tint("energy", 0.80), color=None)
    c.polygon(np.vstack([side(x1 - 0.10), side(x1)[::-1]]), fill=SKIN, color=None)
    for x in (x0, x1 - 0.10, x1):
        c.path(side(x), color="ink", width=1.0 if x != x1 - 0.10 else 0.5)
    for x, y in ((3.63, 2.86), (3.72, 1.62), (3.70, 1.10), (3.63, 0.54)):
        c.polygon(oval(x, y, 0.075, 0.15), fill=BONE, color="ink", width=0.8)
    # the stomach
    out = curve_closed([(1.70, 3.46), (1.76, 2.74), (1.98, 2.84), (2.46, 2.98), (3.06, 2.86), (3.46, 2.52), (3.54, 2.18), (3.40, 1.60), (3.02, 0.96), (2.40, 0.52),
                        (1.62, 0.40), (0.86, 0.58), (0.16, 0.76), (0.16, 1.14), (0.94, 1.02), (1.42, 1.10), (1.62, 1.50), (1.50, 2.10), (1.32, 2.66), (1.27, 3.46)])
    cut = lambda p: (p[:, 1] < 3.08) & (p[:, 0] > 0.62)
    c.polygon(out[cut(out)], fill=GUT, color=None)
    t = np.linspace(0, 2 * np.pi, len(out), endpoint=False)
    nr = normals(out)
    deep = 0.135 + 0.035 * np.sin(26 * t)
    inn = out + nr * deep[:, None]
    c.polygon(inn[cut(inn)], fill=LINING, color=None)
    # the pool of juice, with a level top, clipped by hand to the lining
    level = 1.0
    pool = inn[(inn[:, 1] < level) & cut(inn)]
    c.polygon(pool, fill=JUICE, color=None)
    c.segment((1.66, level), (2.86, level), color=tint("water", 0.3), width=0.9)
    for p, wide in ((out, 1.2), (inn, 0.8)):
        for run in runs(p, cut(p)):
            c.path(run, color="ink", width=wide)
    # folds of the lining
    for p in ([(2.0, 2.52), (2.25, 2.60), (2.6, 2.58)], [(2.05, 1.72), (2.2, 1.45), (2.18, 1.22)], [(2.72, 1.68), (2.62, 1.44), (2.40, 1.24)]):
        line(c, *p, color=tint("rna", 0.45), width=1.2)
    # the hole
    c.polygon([(3.26, h1 - h0 * 0 - 0.12), (4.20, h1 - 0.12), (4.20, h1 + 0.12), (3.26, h1 + 0.12)], fill="white", color=None)
    for m in (1, -1):
        line(c, (3.98, h1 + m * 0.13), (3.66, h1 + m * 0.12), (3.36, h1 + m * 0.13), width=1.3)
    # the flap, pushed aside by the string
    c.polygon(sh.spline([(3.36, h1 + 0.15), (3.40, h1 + 0.07), (3.22, h1 - 0.10), (3.10, h1 - 0.30), (3.02, h1 - 0.28), (3.10, h1 - 0.02), (3.22, h1 + 0.12)], 8, closed=True),
              fill=GUT, color="ink", width=1.0)
    # the string with the beef
    beef = (2.36, 0.90)
    c.spline([(4.62, 1.74), (4.36, 2.14), (4.05, h1 - 0.04), (3.42, h1 - 0.07), (3.20, h1 - 0.20), (2.75, 1.70), (2.40, 1.02)], color="ink", width=1.2, cap="round")
    c.polygon(sh.spline(np.array([(-0.20, -0.08), (-0.20, 0.08), (-0.02, 0.15), (0.19, 0.09), (0.22, -0.06), (0.05, -0.14)]) + beef, 8, closed=True), fill=MEAT, color="ink", width=1.0)
    line(c, (beef[0] - 0.12, beef[1] + 0.04), (beef[0] + 0.02, beef[1] + 0.02), (beef[0] + 0.14, beef[1] + 0.04), color="white", width=1.0)
    # the labels
    say(c, 4.12, 2.92, "skin and ribs", pos="right")
    lead(c, (4.12, 2.92), (3.90, 2.84))
    say(c, 4.12, 2.62, "the hole", pos="right")
    lead(c, (4.12, 2.60), (3.84, h1 + 0.03))
    say(c, 4.16, 1.56, "string", pos="right")
    say(c, 2.62, 2.30, "flap", pos="left")
    lead(c, (2.64, 2.30), (3.08, h1 - 0.12))
    say(c, 0.04, 1.80, "folded lining", pos="right")
    lead(c, (0.90, 1.80), (1.70, 1.76))
    say(c, 0.04, 0.24, "beef", pos="right")
    lead(c, (0.68, 0.24), (1.90, 0.30), (2.22, 0.80))
    say(c, 4.12, 0.34, "outside", pos="right")


def runs(p, keep):
    """The pieces of a closed outline that are kept, each as one open line."""
    k = int(np.argmin(keep))
    p, keep = np.roll(p, -k, axis=0), np.roll(keep, -k)
    out, now = [], []
    for q, ok in zip(p, keep):
        if ok:
            now.append(q)
        elif now:
            out.append(now)
            now = []
    return [np.array(q) for q in out + [now] if len(q) > 1]


def curve_closed(pts, n=420):
    p = sh.spline(pts, 24, closed=True)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    t = np.linspace(0, d[-1], n, endpoint=False)
    return np.stack([np.interp(t, d, p[:, 0]), np.interp(t, d, p[:, 1])], axis=1)


def normals(p):
    """The directions into a closed outline that runs clockwise."""
    d = np.roll(p, -1, axis=0) - np.roll(p, 1, axis=0)
    d /= np.hypot(*d.T)[:, None]
    return np.stack([d[:, 1], -d[:, 0]], axis=1)
