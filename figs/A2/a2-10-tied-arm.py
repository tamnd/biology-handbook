"""A2, Chapter 10, fig:a2-10-tied-arm (section 1). Two bands round an arm, and a finger on a vein. Drawn after the text of Harvey."""

import numpy as np

from _a2_10 import BRIGHT, DARK, SKIN, lead, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.10
BAND = tint("muted", 0.25)


def capsule(p, q, r):
    p, q = np.array(p, float), np.array(q, float)
    u = (q - p) / np.hypot(*(q - p))
    a = np.arctan2(u[1], u[0])
    t = np.linspace(-np.pi / 2, np.pi / 2, 12)
    return np.vstack([q + r * np.c_[np.cos(a + t), np.sin(a + t)], p + r * np.c_[np.cos(a + np.pi + t), np.sin(a + np.pi + t)]])


def arm(c):
    """An arm that hangs down, seen from the side of the palm: outline first, then one fill over all pieces."""
    left = sh.spline([(-0.30, 2.62), (-0.33, 2.10), (-0.31, 1.70), (-0.21, 1.10), (-0.20, 0.92), (-0.25, 0.74), (-0.22, 0.50)], 8)
    right = sh.spline([(0.30, 2.62), (0.33, 2.10), (0.31, 1.70), (0.21, 1.10), (0.20, 0.92), (0.25, 0.74), (0.22, 0.50)], 8)
    parts = [np.vstack([left, right[::-1]]), capsule((0.20, 0.84), (0.40, 0.56), 0.062)]
    parts += [capsule((x, 0.56), (x * 1.08, y), 0.056) for x, y in ((-0.172, 0.30), (-0.058, 0.19), (0.058, 0.16), (0.17, 0.24))]
    for p in parts:
        c.polygon(p, fill="ink", color="ink", width=2.0)
    for p in parts:
        c.polygon(p, fill=SKIN, color=None)
    c.segment((-0.36, 2.62), (0.36, 2.62), color="white", width=3)


def tube(c, pts, wide, fill):
    """A vessel along the points, with a width for each point."""
    p = np.array(pts, float)
    t = np.linspace(0, len(p) - 1, 12 * len(p))
    k = np.arange(len(p))
    x, y, r = (np.interp(t, k, v) for v in (p[:, 0], p[:, 1], np.asarray(wide, float) / 2))
    soft = np.ones(7) / 7
    r = np.convolve(np.pad(r, 3, mode="edge"), soft, "valid")
    x = np.convolve(np.pad(x, 3, mode="edge"), soft, "valid")
    c.polygon(np.vstack([np.c_[x - r, y], np.c_[x + r, y][::-1]]), fill=fill, color="ink", width=0.8)


def band(c, y, half):
    h = 0.075
    c.rounded_rect(-half, y - h, half, y + h, 0.05, fill=BAND, color="ink", width=1.0)
    c.segment((-half + 0.03, y), (half - 0.03, y), color="white", width=0.8)


@figure("a2-10-tied-arm", size=(W, H), panels=3, cols=3, aspect="equal",
        alt="Three drawings of a forearm and hand with an artery and a vein. Panel a: a tight band at the upper end. The artery is swollen above the band and empty below, "
            "and the vein is thin. Panel b: a looser band. The artery runs through, and the vein below the band is swollen with knots at its valves. Panel c: a piece of "
            "the vein, larger. A finger presses on it. Between the finger and the next valve towards the heart the vein is empty and flat.")
def tied_arm(a, b, d):
    for c in (a, b, d):
        c.view(-0.86, 0.86, 0.02, 2.80)
    ys = (2.60, 2.30, 2.20, 2.00, 1.60, 1.20, 0.90, 0.66)
    left = [(-0.13, y) for y in ys]
    right = [(0.13, y) for y in ys]
    arm(a)
    tube(a, left, (0.17, 0.19, 0.17, 0.035, 0.03, 0.03, 0.03, 0.03), BRIGHT)
    tube(a, right, (0.045,) * 8, DARK)
    band(a, 2.13, 0.33)
    arm(b)
    tube(b, left, (0.11, 0.11, 0.11, 0.10, 0.10, 0.09, 0.07, 0.05), BRIGHT)
    y = np.array([2.60, 2.25, 2.10, 1.95, 1.72, 1.66, 1.60, 1.38, 1.32, 1.26, 1.04, 0.98, 0.92, 0.66])
    tube(b, [(0.11, v) for v in y], (0.04, 0.04, 0.04, 0.13, 0.13, 0.21, 0.13, 0.12, 0.20, 0.12, 0.10, 0.16, 0.09, 0.06), DARK)
    band(b, 2.13, 0.35)
    a.caption, b.caption, d.caption = "a tight band", "a looser band", "a finger on a vein"
    for c in (a, b):
        lead(c, (-0.44, 1.50), (-0.135, 1.50))
        say(c, -0.43, 1.50, "artery", pos="left")
        lead(c, (0.46, 1.50), (0.12, 1.50))
        say(c, 0.45, 1.50, "vein", pos="right")
        say(c, 0.40, 2.13, "band", pos="right")
    a.arrow((-0.13, 2.56), (-0.13, 2.26), color="white", width=1.5)
    b.arrow((-0.13, 2.02), (-0.13, 1.72), color="white", width=1.5)
    # the piece of a vein, larger
    c = d
    x = -0.10
    ys = [2.62, 2.10, 1.98, 1.86, 1.76, 1.60, 1.10, 0.96, 0.84, 0.66, 0.56, 0.20]
    tube(c, [(x, v) for v in ys], (0.32, 0.32, 0.42, 0.34, 0.12, 0.05, 0.05, 0.12, 0.32, 0.42, 0.33, 0.32), DARK)
    for v, shut in ((1.86, True), (0.56, False)):
        for s in (-1, 1):
            tip = 0.015 if shut else 0.05
            c.spline([(x + s * 0.165, v), (x + s * 0.10, v + 0.07), (x + s * tip, v + 0.17)], color="white", width=2.0, cap="round")
    # the finger comes from the right
    f = capsule((0.90, 0.92), (0.07, 1.02), 0.125)
    c.polygon(f, fill=SKIN, color="ink", width=1.0)
    c.spline([(0.02, 1.10), (0.10, 1.13), (0.20, 1.115)], color="ink", width=0.7)
    say(c, 0.56, 0.70, "finger")
    say(c, 0.13, 1.38, "empty", pos="right")
    lead(c, (0.22, 1.96), (0.02, 1.96))
    say(c, 0.20, 1.96, "valve", pos="right")
    say(c, 0.13, 2.36, "full", pos="right")
    say(c, 0.13, 0.36, "full", pos="right")
    c.arrow((-0.58, 1.10), (-0.58, 1.72), color="ink", width=1.5)
    say(c, -0.60, 2.02, "to the")
    say(c, -0.60, 1.86, "heart")
