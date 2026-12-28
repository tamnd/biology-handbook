"""E1, Chapter 16, fig:e1-16-opening-plate (index.md). A cotton field with a refuge for the pink bollworm. Our own
drawing, not to scale."""

import numpy as np

from _e1_16 import CODE, EARTH, at, boll, cotton, grub, lines, moth, ring, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.5


def cut_boll(c, x, y, s):
    """A large boll that is cut open, with fibres, seeds and a caterpillar inside."""
    for a in (-1, 1):
        c.polygon(at([(0, -0.5), (0.3 * a, -0.46), (0.64 * a, -0.16), (0.7 * a, 0.3), (0.5 * a, 0.02), (0.2 * a, -0.3)], x, y, s),
                  fill=tint("ink", 0.62), color="ink", width=0.7)
    c.polygon(ring(0.52 * s, 0.46 * s, x, y), fill="white", color="ink", width=1.0)
    rs = np.random.RandomState(3)
    for _ in range(70):
        t, r = rs.uniform(0, 2 * np.pi), 0.42 * np.sqrt(rs.uniform())
        p = np.array([x + r * s * np.cos(t), y + 0.88 * r * s * np.sin(t)])
        d = rs.uniform(-0.05, 0.05, 2) * s
        c.spline([p - d, p + d[::-1] * 0.4, p + d], color="muted", width=0.4)
    for a, b in ((-0.3, 0.16), (-0.1, 0.28), (0.18, 0.26), (0.33, 0.06), (-0.34, -0.08), (0.2, -0.28), (-0.12, -0.3)):
        c.polygon(ring(0.05 * s, 0.065 * s, x + a * s, y + b * s), fill=tint(EARTH, 0.1), color="ink", width=0.5)


@figure("e1-16-opening-plate", size=(W, H), aspect="equal",
        alt="A field of cotton seen from the side. Five plants of cotton that makes the toxin stand on the left, two of"
            " ordinary cotton, kept for the pest, on the right. Brown moths fly over the ordinary cotton. In front a"
            " large boll is cut open and shows a pink caterpillar.")
def opening_plate(c):
    c.view(0, W, 0, H)
    c.polygon([(0, 0.95), (W, 0.95), (W, 1.42), (0, 1.42)], fill=tint(EARTH, 0.72), color=None)
    c.polygon([(3.44, 0.95), (W, 0.95), (W, 1.42), (3.44, 1.42)], fill=tint(EARTH, 0.55), color=None)
    for k, x in enumerate((0.54, 1.13, 1.72, 2.31, 2.9)):
        cotton(c, x, 1.18, 1.18, seed=k)
    for k, x in enumerate((3.98, 4.7)):
        cotton(c, x, 1.18, 1.18, seed=9 + k)
    for x, y, s, a in ((3.98, 2.76, 0.27, 40), (4.45, 2.62, 0.24, -30), (4.92, 2.78, 0.27, 15), (3.45, 2.62, 0.25, 70), (2.98, 2.76, 0.23, 60)):
        moth(c, x, y, s, angle=a)
    c.text((1.45, 3.2), "\\strut cotton that makes the toxin")
    c.segment((3.42, 0.95), (3.42, 1.42), color="ink", width=0.7, dash="dashed")
    lines(c, 4.42, 3.36, ["ordinary cotton,", "kept for the pest"])
    cut_boll(c, 1.0, 0.56, 1.05)
    grub(c, 1.0, 0.55, 0.62, fill=tint("accent", 0.55), angle=12)
    c.text((1.95, 0.64), "\\strut a boll, cut open,", pos="right")
    c.text((1.95, 0.64 - 0.165), "\\strut with the pink bollworm", pos="right")
    c.segment((1.92, 0.58), (1.58, 0.56), color="ink", width=0.7)
