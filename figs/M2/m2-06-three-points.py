"""M2, Chapter 6, fig:m2-06-three-points. Citrate on a surface with three places (after Ogston 1948)."""

import numpy as np
from _m2_06 import inch, lines, tint
from bhb.figlib import figure

MID = np.array([0.0, 0.3])
FOOT = {1: np.array([-0.72, -0.42]), 2: np.array([0.18, -0.72]), 3: np.array([0.76, -0.3])}
UP = np.array([0.0, 1.0])


def end(c, p, kind, tone, fill, r=0.13, **kw):
    """The end of a group: a round one for an arm, a square for OH, a triangle for the carboxylate."""
    x, y = p
    if kind == "arm":
        c.circle(p, r, n=40, color=tone, fill=fill, width=1.0, **kw)
    elif kind == "square":
        k = 0.86 * r
        c.path([(x - k, y - k), (x + k, y - k), (x + k, y + k), (x - k, y + k)], closed=True, color=tone, fill=fill, width=1.0, **kw)
    else:
        c.path([(x - 1.15 * r, y - 0.75 * r), (x + 1.15 * r, y - 0.75 * r), (x, y + 1.15 * r)], closed=True, color=tone, fill=fill, width=1.0, **kw)


@figure(
    "m2-06-three-points",
    size=(5.2, 2.95),
    alt=(
        "Two drawings of one molecule over a surface with three hollows: a round one, a square one and a triangular one. The"
        " molecule has a carbon atom in its middle and four groups: two arms with round ends, one white and one red, a square and a"
        " triangle. On the left the white arm, the square and the triangle stand over the three hollows of their own shape, and the"
        " red arm points up. On the right the red arm stands over the round hollow, and then the triangle stands over the square"
        " hollow and the square over the triangular one."
    ))
def three_points(c):
    inch(c)
    for x, fits in ((0.0, True), (2.75, False)):
        X = np.array([x, 0.0])
        c.path([X + p for p in ((-1.2, -0.92), (0.8, -1.12), (1.2, -0.42), (-0.75, -0.18))], closed=True, fill=tint("ink", 0.9), color="muted", width=0.8)
        for k, kind in ((1, "arm"), (2, "square"), (3, "triangle")):
            end(c, X + FOOT[k] - (0, 0.0), kind, "ink", tint("ink", 0.55), 0.17)
        lift = np.array([0, 0.33])
        ends = [(1, "arm", None if fits else "accent"), (2, "square" if fits else "triangle", None), (3, "triangle" if fits else "square", None)]
        for k, kind, tone in ends:
            p = X + FOOT[k] + lift
            c.segment(X + MID, p, width=2.2, color=tone or "ink")
            end(c, p, kind, tone or "ink", tone or "white", 0.13, layer=5)
            if kind == {1: "arm", 2: "square", 3: "triangle"}[k]:
                c.path([p - (0, 0.15), X + FOOT[k] + (0, 0.05)], color="muted", width=0.9, dash="densely dashed", layer=6)
        tone = "accent" if fits else None
        c.segment(X + MID, X + UP, width=2.2, color=tone or "ink")
        end(c, X + UP, "arm", tone or "ink", tone or "white", 0.13, layer=5)
        c.circle(X + MID, 0.075, n=32, fill="ink", color="ink", width=0.8, layer=6)
        c.text(X + (0.0, -1.32), "fits in three places" if fits else "fits in one place")
    c.text((0.2, 1.0), "new arm", pos="right", gap=0, color="accent")
