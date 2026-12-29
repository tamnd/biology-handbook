"""A2, Chapter 8, fig:a2-08-two-answers (section 5). The adrenal gland cut open on its kidney, and the times of its two answers."""

import math

import numpy as np

from _a2_08 import GREY, KIDNEY, PALE, SHADE, lead, organ, placed, say, vessel, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.95
CAP = [(-0.52, -0.16), (-0.44, 0.10), (-0.22, 0.34), (0.02, 0.44), (0.24, 0.32), (0.44, 0.06), (0.50, -0.18), (0.28, -0.08), (0.0, -0.02), (-0.28, -0.07)]


def organs(c):
    say(c, 0.02, H - 0.11, "(a)~two glands in one coat", pos="right")
    x, y = 1.20, 1.28
    organ(c, KIDNEY, x + 0.02, y - 0.62, 1.12, fill=PALE)
    say(c, x - 0.02, y - 0.38, "kidney")
    p = placed(sh.spline(CAP, 12, closed=True), x, y, 1.0)
    c.polygon(p, fill=SHADE, color="ink", width=1.1)
    m = placed(sh.spline([(-0.34, -0.02), (-0.20, 0.16), (0.02, 0.27), (0.20, 0.15), (0.33, -0.02), (0.16, 0.05), (0.0, 0.09), (-0.16, 0.05)], 12, closed=True), x, y, 1.0)
    c.polygon(m, fill=tint("accent", 0.15), color="ink", width=0.8)
    # the nerve into the middle
    c.spline([(0.36, 2.30), (0.62, 2.06), (0.88, 1.74), (1.07, 1.44)], color="ink", width=1.8)
    c.circle((1.08, 1.42), 0.035, fill="ink", color=None, n=16)
    say(c, 0.36, 2.42, "nerve")
    # the vessel to the rim
    vessel(c, [(2.06, 2.30), (1.94, 2.04), (1.74, 1.72), (1.56, 1.46)], 0.11)
    for u, v in ((2.00, 2.17), (1.89, 1.96), (1.78, 1.79), (1.66, 1.61)):
        c.circle((u, v), 0.026, fill="ink", color=None, n=14)
    say(c, 2.02, 2.42, "ACTH")
    say(c, 1.88, 1.02, "cortex", pos="right")
    lead(c, (1.86, 1.03), (1.64, 1.16))
    say(c, 0.52, 1.00, "medulla", pos="left")
    lead(c, (0.52, 1.06), (0.97, 1.36))


def times(c):
    x0, x1 = 2.96, 5.22
    say(c, x0 - 0.10, H - 0.11, "(b)~when each one works", pos="right")
    f = lambda s: x0 + math.log10(s) * (x1 - x0) / math.log10(1.6 * 86400)
    base = 0.42
    c.path([(x0, base), (x1 + 0.04, base)], color="ink", width=0.8, arrow="->")
    for s, words in ((1, "1 s"), (60, "1 min"), (3600, "1 h"), (86400, "1 day")):
        c.path([(f(s), base), (f(s), 2.44)], color="muted", width=0.6, dash="dashed")
        c.segment((f(s), base), (f(s), base - 0.05), color="ink", width=0.8)
        say(c, f(s), base - 0.17, words)
    for y, a, b, words, fill in ((2.04, 1, 10, "nerve to the heart", GREY), (1.42, 5, 1200, "adrenaline", tint("accent", 0.15)), (0.80, 300, 6 * 3600, "cortisol", SHADE)):
        u, v = f(a), f(b)
        c.polygon([(u, y - 0.08), (v, y - 0.08), (v, y + 0.08), (u, y + 0.08)], fill=fill, color="ink", width=0.8)
        mid = max((u + v) / 2, x0 + 0.62)
        half = {"nerve to the heart": 0.62, "adrenaline": 0.38, "cortisol": 0.30}[words]
        c.polygon([(mid - half, y + 0.12), (mid + half, y + 0.12), (mid + half, y + 0.33), (mid - half, y + 0.33)], fill="white", color=None)
        say(c, mid, y + 0.22, words)
    c.circle((f(1800), 0.80), 0.045, fill="ink", color=None, n=20)
    assert np.isclose(f(1), x0)


@figure("a2-08-two-answers", size=(W, H), aspect="equal",
        alt="Left, panel a: a kidney with a cap on it, the adrenal gland, cut open to show a pale rim and a dark middle. From the top left a nerve runs from the spinal "
            "cord into the middle. From the top right a vessel brings ACTH from the pituitary to the rim. Right, panel b: a time line from 1 second to 1 day. A bar for "
            "the nerve to the heart starts at the left end. A bar for adrenaline runs from some seconds to about 20 minutes. A bar for cortisol runs from some minutes "
            "to several hours, with a dot at its top at about half an hour.")
def answers(c):
    c.view(0, W, 0, H)
    organs(c)
    times(c)
