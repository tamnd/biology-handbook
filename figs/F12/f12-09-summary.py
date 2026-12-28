"""F12, Chapter 9, fig:f12-09-summary (summary.md). The chapter in three pictures: who, how, what comes of it."""

import numpy as np

from _f12_09 import GREY, LONG_NOSE, MID, PALE, RED, SHORT_NOSE, cut_head, dog, head, line, put, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.62
COLS = [(0.02, 1.70), (1.80, 3.48), (3.58, W - 0.02)]


def air(c, q, pts):
    p = q(sh.spline(pts, 10))
    c.path(p[:-6], color="ink", width=0.8, dash="dashed")
    c.arrow(p[-7], p[-1], color="ink", width=0.8)


@figure("f12-09-summary", size=(W, H), aspect="equal",
        alt="Three panels. Who: an old wolf at the top, with one branch to a wolf of today and one branch to three dogs of different size. How: a row of three dogs, one of "
            "them small and coloured, with an arrow down to a row of three smaller dogs, and an arrow that leads back to the start. What comes of it: the cut head of a "
            "dog with a long nose and a wide way for the air, and below it one with a short nose and a narrow way.")
def summary(c):
    c.view(0, W, 0, H)
    for (x0, x1), name in zip(COLS, ("Who", "How", "What comes of it"), strict=True):
        c.rounded_rect(x0, 0.02, x1, H - 0.28, 0.08, color="muted", width=0.8, fill="white")
        head(c, (x0 + x1) / 2, H - 0.12, name)
    # who
    say(c, 0.86, 2.17, "old wolves")
    dog(c, put(0.84, 1.54, 0.38), "wolf", fill=PALE, k=0.65)
    c.segment((0.86, 1.48), (0.86, 1.34), width=1.2)
    c.segment((0.34, 1.34), (1.18, 1.34), width=1.2)
    c.segment((0.34, 1.34), (0.34, 0.96), width=1.2)
    c.segment((1.18, 1.34), (1.18, 0.96), width=1.2)
    dog(c, put(0.29, 0.44, 0.26), "wolf", fill=GREY, k=0.6)
    dog(c, put(0.81, 0.44, 0.20), "village", fill=MID, k=0.55)
    dog(c, put(1.18, 0.44, 0.27), "dane", fill=MID, k=0.55)
    dog(c, put(1.56, 0.44, 0.10), "pom", fill=RED, k=0.45)
    say(c, 0.33, 0.22, "wolf")
    say(c, 1.20, 0.22, "dogs")
    # how
    for x, s, f in ((2.03, 0.27, GREY), (2.53, 0.26, GREY), (2.99, 0.20, RED)):
        dog(c, put(x, 1.68, s), "village", fill=f, k=0.6)
    c.arrow((2.94, 1.50), (2.94, 1.00), color="ink", width=1.4)
    say(c, 2.84, 1.28, "their young", pos="left")
    for x, s in ((2.06, 0.22), (2.53, 0.20), (2.97, 0.19)):
        dog(c, put(x, 0.56, s), "village", fill=GREY, k=0.6)
    back = np.array([(3.18, 0.72), (3.34, 0.86), (3.37, 1.24), (3.34, 1.62), (3.25, 1.78)])
    line(c, *back[:-1], width=1.1)
    c.arrow(back[-2], back[-1], color="ink", width=1.1)
    say(c, 2.64, 0.26, "again and again")
    # what comes of it
    a, b = put(3.86, 1.34, 0.44), put(3.98, 0.40, 0.44)
    cut_head(c, a, **LONG_NOSE, k=0.7)
    air(c, a, [(2.45, 0.90), (1.90, 0.93), (1.40, 0.94), (1.00, 0.91), (0.72, 0.72), (0.54, 0.42), (0.46, 0.10)])
    cut_head(c, b, **SHORT_NOSE, k=0.7)
    air(c, b, [(1.62, 0.97), (1.20, 0.98), (1.00, 0.955), (0.80, 0.84), (0.60, 0.62), (0.47, 0.34), (0.44, 0.10)])
    say(c, 4.42, 1.22, "wide way")
    say(c, 4.42, 0.22, "narrow way")
