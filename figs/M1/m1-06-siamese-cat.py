"""M1, Chapter 6, fig:m1-06-siamese-cat (section 8). A Siamese cat: dark fur on the cool ends, pale fur on the warm body."""

import math

import numpy as np

from _m1_06 import head, inch, lead, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.2
PALE, DARK = tint("membrane", 0.86), tint("ink", 0.18)
EDGE = "ink"


def turn(p, deg, at):
    a = math.radians(deg)
    return np.asarray(p) @ np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]]) + at


def oval(x, y, a, b, n=60):
    t = np.linspace(0, 2 * math.pi, n, endpoint=False)
    return np.column_stack([x + a * np.cos(t), y + b * np.sin(t)])


def cat(c, x, y, s=1.0):
    """A sitting cat from the front, x and y at the middle of its feet."""
    q = lambda pts: [(x + s * a, y + s * b) for a, b in pts]          # noqa: E731
    # tail, round the right side to the front
    t = sh.spline(np.array([(0.52, 0.16), (0.86, 0.10), (1.06, 0.30), (0.98, 0.62), (0.80, 0.78)]), 12)
    for wide, col in ((13.0, EDGE), (11.4, DARK)):
        c.path(q(t), color=col, width=wide * s)
        c.circle(q(t)[-1], wide * s / 144, fill=col, color=None)
    # body
    body = sh.spline(np.array([(-0.30, 1.42), (-0.46, 1.10), (-0.60, 0.62), (-0.66, 0.24), (-0.52, 0.04), (0.0, 0.02), (0.52, 0.04), (0.66, 0.24), (0.60, 0.62), (0.46, 1.10), (0.30, 1.42)]), 10)
    c.polygon(q(body), fill=PALE, color=EDGE, width=1.2)
    for m in (1, -1):                           # the hind feet
        c.polygon(q(oval(0.46 * m, 0.08, 0.20, 0.10)), fill=DARK, color=EDGE, width=1.0)
        c.path(q(sh.spline(np.array([(0.33 * m, 0.16), (0.30 * m, 0.40), (0.44 * m, 0.62)]), 10)), color=EDGE, width=0.8)
    for m in (1, -1):                           # the front legs
        leg = np.array([(0.03 * m, 0.95), (0.24 * m, 0.95), (0.23 * m, 0.10), (0.03 * m, 0.10)])
        c.polygon(q(leg), fill=PALE, color=None)
        c.path(q([(0.24 * m, 0.80), (0.23 * m, 0.10)]), color=EDGE, width=1.0)
        low = [(0.03 * m, 0.34), (0.235 * m, 0.34), (0.23 * m, 0.10), (0.03 * m, 0.10)]
        c.polygon(q(low), fill=DARK, color=None)
        c.polygon(q(oval(0.14 * m, 0.08, 0.13, 0.085)), fill=DARK, color=EDGE, width=1.0)
    c.path(q([(0.0, 0.72), (0.0, 0.05)]), color=EDGE, width=1.0)
    # head
    for m in (1, -1):
        ear = sh.spline(np.array([(0.12 * m, 1.98), (0.32 * m, 2.24), (0.46 * m, 2.42), (0.50 * m, 2.18), (0.46 * m, 1.78)]), 10)
        c.polygon(q(ear), fill=DARK, color=EDGE, width=1.2)
        c.polygon(q([(0.27 * m, 2.03), (0.42 * m, 2.27), (0.43 * m, 1.90)]), fill=tint("ink", 0.50), color=None)
    c.polygon(q(sh.spline(np.array([(0.0, 2.06), (0.30, 1.98), (0.48, 1.74), (0.42, 1.48), (0.20, 1.32), (0.0, 1.28), (-0.20, 1.32), (-0.42, 1.48), (-0.48, 1.74), (-0.30, 1.98), (0.0, 2.06)]), 10)), fill=PALE, color=EDGE, width=1.2)
    mask = sh.spline(np.array([(0.0, 1.92), (0.20, 1.86), (0.34, 1.70), (0.30, 1.50), (0.15, 1.36), (0.0, 1.33), (-0.15, 1.36), (-0.30, 1.50), (-0.34, 1.70), (-0.20, 1.86), (0.0, 1.92)]), 10)
    c.polygon(q(mask), fill=DARK, color=None)
    for m in (1, -1):
        eye = turn(oval(0, 0, 0.095, 0.062), 12 * m, np.array([0.18 * m, 1.70]))
        c.polygon(q(eye), fill=tint("water", 0.35), color="white", width=0.7)
        c.polygon(q(oval(0.18 * m, 1.70, 0.020, 0.052)), fill="ink", color=None)
        for k in (-1, 0, 1):
            c.path(q([(0.12 * m, 1.49 + 0.015 * k), (0.62 * m, 1.50 + 0.07 * k)]), color=tint("ink", 0.45), width=0.5)
    c.polygon(q([(-0.055, 1.585), (0.055, 1.585), (0.0, 1.525)]), fill="ink", color="white", width=0.4)
    c.path(q(sh.spline(np.array([(-0.11, 1.45), (-0.05, 1.435), (0.0, 1.475), (0.05, 1.435), (0.11, 1.45)]), 8)), color="white", width=0.8)


@figure("m1-06-siamese-cat", size=(W, H), aspect="equal",
        alt="A sitting Siamese cat seen from the front. Its ears, the middle of its face, its feet and its tail are dark. Its body and neck are pale. "
            "Lines lead from the words cool and dark at the left to an ear and a foot, and from the words warm and pale at the right to the body.")
def siamese(c):
    inch(c)
    c.view(0, W, 0, H)
    x, y, s = 2.55, 0.10, 1.24
    cat(c, x, y, s)
    head(c, 0.62, 2.02, "cool ends")
    say(c, 0.62, 1.80, "enzyme works")
    say(c, 0.62, 1.60, "dark fur")
    lead(c, (1.10, 2.16), (x - 0.44 * s, y + 2.14 * s))
    lead(c, (1.00, 1.48), (x - 0.50 * s, y + 0.14 * s))
    head(c, 4.62, 2.02, "warm body")
    say(c, 4.62, 1.80, "enzyme fails")
    say(c, 4.62, 1.60, "pale fur")
    lead(c, (4.10, 1.74), (x + 0.40 * s, y + 1.02 * s))
