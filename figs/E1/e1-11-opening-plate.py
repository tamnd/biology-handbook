"""E1, Chapter 11, fig:e1-11-opening-plate (index.md). Two male wild turkeys display side by side for a hen. The forms
follow photographs of displaying males: tail spread in a fan, wings low, head drawn back. Not to scale."""

import math

from _e1_11 import CODE, FAINT, GREY, PALE, WARM, oval, place, sheet, w, words  # noqa: F401
from bhb.figlib import figure, tint


def tom(c, x, y, s, band, look=1):
    """A displaying male from the front, standing at (x, y), about 3.5 s high."""
    at = place(x, y, s)
    hub, n, first, last = (0.0, 1.55), 15, -8, 188
    each = (last - first) / n
    for k in range(n):
        a = first + (k + 0.5) * each

        def p(r, d, a=a):
            t = math.radians(a + d)
            return hub[0] + r * math.cos(t), hub[1] + r * math.sin(t)

        h = each / 2
        c.path(at([p(0.3, -h), p(1.72, -h), p(1.86, -0.55 * h), p(1.9, 0), p(1.86, 0.55 * h), p(1.72, h), p(0.3, h)]),
               closed=True, fill=PALE, width=0.8)
        c.path(at([p(1.45, -h), p(1.45, h), p(1.66, h), p(1.66, -h)]), closed=True, fill=band, width=0.5)
        c.segment(*at([p(0.7, 0), p(1.42, 0)]), color="muted", width=0.5)
    for side in (-1, 1):
        c.segment(*at([(side * 0.26, 0.5), (side * 0.26, 0.05)]), width=1.6)
        for toe in (-0.17, 0.0, 0.17):
            c.segment(*at([(side * 0.26, 0.06), (side * 0.26 + toe, -0.04)]), width=1.1)
        c.spline(at([(side * a, b) for a, b in ((0.5, 1.75), (0.92, 1.5), (1.12, 0.9), (1.12, 0.2), (0.86, 0.12),
                                               (0.62, 0.6))]), closed=True, fill="white", width=0.9)
        for a, b in ((1.1, 0.75), (1.12, 0.55), (1.11, 0.35)):
            c.segment(*at([(side * 0.68, b - 0.02), (side * a, b)]), color="muted", width=0.6)
    oval(c, *at([(0, 1.18)])[0], 0.74 * s, 0.82 * s, fill=GREY, width=1.0)
    for row, (b, half) in enumerate(((0.62, 0.3), (0.86, 0.45), (1.1, 0.52), (1.34, 0.5))):
        m = 4 + min(row, 2)
        for i in range(m):
            a = -half + 2 * half * i / (m - 1)
            c.arc(at([(a, b)])[0], 0.1 * s, 200, 340, n=8, color="muted", width=0.6)
    for a in (-0.05, 0.0, 0.05):
        c.segment(*at([(a, 1.22), (1.6 * a, 0.72)]), width=0.9)
    c.spline(at([(-0.2, 1.62), (-0.13, 1.95), (-0.12, 2.2), (0.12, 2.2), (0.15, 1.95), (0.2, 1.62), (0.0, 1.5)]),
             closed=True, fill=band, width=0.9)
    oval(c, *at([(0.02 * look, 2.32)])[0], 0.2 * s, 0.18 * s, fill="white", width=0.9)
    c.path(at([(look * 0.18, 2.4), (look * 0.42, 2.27), (look * 0.19, 2.24)]), closed=True, fill=PALE, width=0.8)
    c.spline(at([(look * 0.13, 2.2), (look * 0.24, 2.1), (look * 0.2, 1.92), (look * 0.1, 2.02)]), closed=True, fill=band,
             width=0.8)
    c.point(at([(look * 0.08, 2.36)])[0], r=1.0)


def hen(c, x, y, s):
    """A hen from the side, looking to the left, standing at (x, y)."""
    at = place(x, y, s, -1)
    for a in (-0.05, 0.2):
        c.path(at([(a, 0.75), (a + 0.04, 0.35), (a, 0.03)]), width=1.3)
        for toe in (-0.12, 0.05, 0.17):
            c.segment(*at([(a, 0.03), (a + toe, -0.04)]), width=0.9)
    c.spline(at([(-0.62, 1.1), (-1.3, 0.98), (-1.42, 0.78), (-1.2, 0.72), (-0.6, 0.82)]), closed=True, fill="white",
             width=0.9)
    c.spline(at([(-0.85, 1.0), (-0.45, 1.48), (0.15, 1.56), (0.48, 1.72), (0.56, 2.05), (0.66, 2.2), (0.8, 2.12),
                 (0.78, 1.8), (0.88, 1.35), (0.74, 0.85), (0.3, 0.56), (-0.35, 0.62)]), closed=True, fill=PALE, width=1.0)
    c.path(at([(0.76, 2.18), (0.98, 2.06), (0.79, 2.04)]), closed=True, fill="white", width=0.8)
    c.point(at([(0.68, 2.12)])[0], r=1.0)
    c.spline(at([(0.4, 1.2), (-0.1, 1.32), (-0.65, 1.05), (-0.95, 0.86), (-0.35, 0.78), (0.25, 0.88)]), closed=True,
             fill="white", width=0.8)
    for a in (-0.1, -0.3, -0.5):
        c.segment(*at([(a + 0.12, 1.1), (a - 0.05, 0.84)]), color="muted", width=0.6)


@figure("e1-11-opening-plate", size=(w(1), 7.8 / 2.54), aspect="equal",
        alt="A drawing of a grassy hill in spring. Two male wild turkeys stand side by side with their tails spread like"
            " fans, their wings low and their necks drawn back. The left male is marked mates. The right male is marked"
            " helps. A smaller hen stands on the right and looks towards them.")
def opening_plate(c):
    sheet(c, 13.4, 7.8)

    def ground(x):
        return 1.35 + 0.75 * math.exp(-((x - 5.2) / 4.6) ** 2)

    c.path([(0.1 * i, 3.1 + 0.8 * math.sin(0.42 * i * 0.1 + 0.4) + 0.012 * i) for i in range(135)], color="light",
           width=1.2)
    top = [(0.1 * i, ground(0.1 * i)) for i in range(135)]
    c.path([(0, 0.95), *top, (13.4, 0.95)], color=None, fill=FAINT, closed=True)
    c.path(top, color="muted", width=1.0)
    for x in (0.35, 0.8, 4.5, 4.95, 5.4, 9.2, 9.7, 10.2, 12.6, 13.0):
        for d in (-0.13, 0.0, 0.13):
            c.segment((x + 0.4 * d, ground(x) - 0.05), (x + d, ground(x) + 0.32 - abs(d)), color="muted", width=0.8)
    tom(c, 2.5, ground(2.5) - 0.05, 1.22, tint("ink", 0.5))
    tom(c, 7.25, ground(7.25) - 0.05, 1.22, tint("accent", 0.45))
    hen(c, 11.5, ground(11.5) - 0.05, 1.05)
    words(c, 2.5, 0.45, "mates")
    words(c, 7.25, 0.45, "helps", color="accent")
    words(c, 11.5, 0.45, "hen")
