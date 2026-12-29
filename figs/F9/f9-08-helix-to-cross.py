"""F9, Chapter 8, fig:f9-08-helix-to-cross. From a zigzag to a cross, and a computed pattern of two helical chains of
points: radius 10, turn 34, step 3.4 angstrom, shift 3/8 of a turn. The strength on layer line l is
J_n(2 pi R r)^2 with n = l (or l - 10 near the tenth line) times 4 cos^2(3 pi l / 8)."""

import math

from _f9_08 import CODE, rect, w, words  # noqa: F401
from bhb.figlib import figure, tint


def bessel(n, x, steps=200):
    n = abs(n)
    return sum(math.cos(n * t - x * math.sin(t)) for t in [math.pi * (k + 0.5) / steps for k in range(steps)]) / steps


def strength(line, big_r):
    a = 2 * math.pi * 10 * big_r
    chain = bessel(line, a) ** 2 + bessel(line - 10, a) ** 2
    return chain * 4 * math.cos(3 * math.pi * line / 8) ** 2


assert strength(4, 0.085) < 1e-12
assert round(4 * math.cos(3 * math.pi / 8) ** 2, 3) == 0.586


@figure("f9-08-helix-to-cross", size=(w(1), 2.55), panels=3, aspect="equal",
        alt="Three panels. Panel a: a zigzag, one set of strokes red and the other black. Panel b: the two sets of parallel"
            " strokes, each with an arrow at a right angle to it; the arrows make a cross. Panel c: a computed pattern of"
            " grey spots on level lines, a cross with an empty line 4 and strong spots on line 10.")
def helix_to_cross(a, b, c):
    for p in (a, b, c):
        p.view(0, 5, 0, 6.4)
    # (a) the zigzag: strokes of slope +-, turn 1.2 units, radius 1.1
    r, h = 1.1, 0.6
    for k in range(9):
        y0 = 0.5 + h * k
        left = k % 2 == 0
        a.segment((2.5 - r if left else 2.5 + r, y0), (2.5 + r if left else 2.5 - r, y0 + h),
                  color="accent" if left else "ink", width=1.8)
    a.caption = "a helix from the side"
    # (b) the two sets and their directions, at a right angle to the strokes
    n = math.hypot(2 * r, h)
    ux, uy = -h / n, 2 * r / n
    for sx, col in ((1, "accent"), (-1, "ink")):
        for k in range(-1, 2):
            y = 3.2 + 0.42 * k
            b.segment((2.5 - sx * 0.8, y - 0.8 * h / (2 * r)), (2.5 + sx * 0.8, y + 0.8 * h / (2 * r)), color=col, width=1.3)
        for s in (1, -1):
            b.arrow((2.5 + s * sx * ux * 0.95, 3.2 + s * uy * 0.95), (2.5 + s * sx * ux * 2.8, 3.2 + s * uy * 2.8), color=col, width=1.2)
    b.caption = "two directions of rays"
    # (c) the computed pattern
    rect(c, 0.2, 0.2, 4.8, 6.2, fill="white", color="ink", width=1.0)
    u = 0.27
    top = 0.36
    for line in range(-10, 11):
        for k in range(-44, 45):
            big = abs(k) * 0.0035
            s = strength(abs(line), big)
            if line == 0 and big < 0.03:
                continue
            g = min(1.0, (s / top) ** 0.6)
            if g < 0.16:
                continue
            x, y = 2.5 + (1 if k > 0 else -1) * big * 34 * u, 3.2 + line * u
            if abs(x - 2.5) < 2.2:
                c.segment((x - 0.022, y), (x + 0.022, y), color=tint("ink", 1 - g), width=4.2)
    for line in (4, -4):
        c.path([(0.35, 3.2 + line * u), (4.65, 3.2 + line * u)], color="accent", width=0.7, dash="dashed")
    c.caption = "computed pattern"
