"""L5, Chapter 12, fig:l5-12-edge-rule (02-how-big-is-the-square.md). The two sides that count and the two that do not, and
why each plant is then counted once. Our own drawing."""

from _l5_12 import CODE, GREEN, frame, lines, rosette, w  # noqa: F401
from bhb.figlib import figure, tint

R = 0.13
SIDE = 1.2
# (x, y, turn) in units of the side; the square runs from 0 to 1 in x and y
INSIDE = ((0.32, 0.62, 0), (0.66, 0.36, 15), (0.68, 0.74, 30))
ON_IN = ((0.0, 0.42, 5), (0.36, 1.0, 20))                 # on the left side, on the upper side
ON_OUT = ((1.0, 0.6, 12), (0.4, 0.0, 8), (1.0, 1.0, 0))   # on the right side, on the lower side, on the corner of upper and right


def counted(x, y, r=R / SIDE):
    """The rule: a plant counts when it lies in the square or touches its left or upper side, and does not touch the right or lower side."""
    touches = -r < x < 1 + r and -r < y < 1 + r
    return touches and not (x + r > 1 or y - r < 0)


assert all(counted(x, y) for x, y, _ in INSIDE + ON_IN) and not any(counted(x, y) for x, y, _ in ON_OUT)


@figure("l5-12-edge-rule", size=(w(1), 2.5), panels=2, aspect="equal",
        alt="Two panels. Panel a, one square: the left and the upper side are marked in, the right and the lower side"
            " out. Of eight plants, three inside, one on the left and one on the upper side are green and count. One on"
            " the right side, one on the lower side and one on the upper right corner are white and do not count. Panel b,"
            " four squares side by side: a plant on the common side of the two upper squares has an arrow into the right"
            " one, and a plant on the point where all four meet has an arrow into the lower right one.")
def edge_rule(a, b):
    for c in (a, b):
        c.view(0, 2.55, 0, 2.1)
    x0, y0 = 0.62, 0.42
    a.polygon([(x0, y0), (x0 + SIDE, y0), (x0 + SIDE, y0 + SIDE), (x0, y0 + SIDE)], fill=tint(GREEN, 0.88), color=None)
    a.path([(x0, y0), (x0, y0 + SIDE), (x0 + SIDE, y0 + SIDE)], color="accent", width=2.4)
    a.path([(x0, y0), (x0 + SIDE, y0), (x0 + SIDE, y0 + SIDE)], color="ink", width=1.2, dash="dashed")
    for group, fill in ((INSIDE, tint(GREEN, 0.3)), (ON_IN, tint(GREEN, 0.3)), (ON_OUT, "white")):
        for x, y, q in group:
            rosette(a, x0 + SIDE * x, y0 + SIDE * y, R, fill=fill, turn=q)
    a.text((0.42, y0 + 0.95), "\\strut in", color="accent")
    a.text((x0 + 0.9, y0 + SIDE + 0.17), "\\strut in", color="accent")
    a.text((x0 + SIDE + 0.22, y0 + 0.3), "\\strut out")
    a.text((x0 + 0.9, y0 - 0.17), "\\strut out")
    a.caption = "one square"
    s, bx, by = 0.86, 0.4, 0.17
    b.polygon([(bx, by), (bx + 2 * s, by), (bx + 2 * s, by + 2 * s), (bx, by + 2 * s)], fill=tint(GREEN, 0.88), color="ink", width=1.0)
    b.segment((bx + s, by), (bx + s, by + 2 * s), color="ink", width=1.0)
    b.segment((bx, by + s), (bx + 2 * s, by + s), color="ink", width=1.0)
    for x, y, u, v in ((bx + s, by + 1.55 * s, 0.38, 0.0), (bx + s, by + s, 0.32, -0.32)):
        rosette(b, x, y, R)
        b.arrow((x + 0.34 * u, y + 0.34 * v), (x + u, y + v), color="accent", width=1.6)
    b.caption = "four squares"
