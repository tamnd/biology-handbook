"""F11, Chapter 14, fig:opening-plate. A form that was not sent, a glove before a mirror and an empty chair."""

from _f11_14 import CODE, GLASS, WOOD, WOOD2, box, hand, hx, mid, w  # noqa: F401
from _f11_table import empty_chair
from bhb.figlib import figure


@figure("f11-14-opening-plate", size=(w(1), 3.05), aspect="equal",
        alt="A desk with a paper form on the left. The form has grey lines for its words and an empty box at the foot, "
            "and a pen with its cap on lies beside it. In the middle stands a mirror on a foot. Before it stands a "
            "right glove, seen from the back. The mirror shows the palm of a left glove. To the right of the desk "
            "stands an empty chair. Labels: the form that was not sent; a right glove; a left one in the mirror; "
            "an empty chair.")
def opening_plate(c):
    # the desk, a little from above
    for x in (0.2, 3.72):
        box(c, x, 0.32, x + 0.12, 0.62, fill=WOOD2, width=0.9)
    box(c, 0.03, 0.6, 4.02, 0.72, fill=WOOD2, width=0.9)
    c.path([(0.03, 0.72), (4.02, 0.72), (3.82, 1.42), (0.23, 1.42)], closed=True, color="ink", width=0.9, fill=WOOD)
    # the form lies on the desk
    x0, x1, y0, y1, d = 0.42, 1.52, 0.8, 1.36, 0.14

    def p(u, v):
        return (x0 + d * v + u * (x1 - x0 - 0.1 * v), y0 + v * (y1 - y0))
    c.path([p(0, 0), p(1, 0), p(1, 1), p(0, 1)], closed=True, color="ink", width=0.9, fill="white")
    c.segment(p(0.25, 0.9), p(0.75, 0.9), color="ink", width=1.6)
    for v in (0.76, 0.65, 0.54, 0.43):
        c.segment(p(0.1, v), p(0.9 if v > 0.5 else 0.6, v), color="muted", width=0.7)
    c.path([p(0.52, 0.1), p(0.9, 0.1), p(0.9, 0.3), p(0.52, 0.3)], closed=True, color="ink", width=0.8)
    c.segment((1.68, 0.86), (1.86, 1.22), color="ink", width=3.6)
    c.segment((1.69, 0.88), (1.76, 1.02), color="muted", width=2.2)
    # the mirror and the two gloves
    box(c, 2.28, 1.1, 3.38, 1.2, fill=WOOD2, width=0.9)
    box(c, 2.33, 1.2, 3.33, 2.72, fill=WOOD2, width=1.0)
    box(c, 2.4, 1.27, 3.26, 2.65, fill=GLASS, width=0.8)
    glove = hx("9DBFA8")
    hand(c, 2.95, 2.02, 0.66, side=-1, fill=hx("D3E4DA"), width=0.9)
    c.spline([(2.87, 1.98), (2.97, 1.92), (3.06, 1.96)], color="muted", width=0.8)
    c.spline([(2.86, 1.86), (2.93, 1.76), (2.95, 1.62)], color="muted", width=0.8)
    box(c, 2.36, 0.83, 2.72, 0.9, fill=WOOD2, width=0.8)
    hand(c, 2.55, 1.46, 0.78, side=-1, fill=glove)
    for dx in (-0.04, 0.05, 0.14):
        c.segment((2.55 + dx - 0.03, 1.5), (2.55 + dx - 0.02, 1.32), color="muted", width=0.8)
    c.path([(2.39, 0.99), (2.68, 0.99)], color="ink", width=0.8)            # the hem of the glove
    # the chair
    empty_chair(c, 4.62, 0.32, 1.25)
    mid(c, 0.98, 1.72, ["the form that", "was not sent"])
    c.segment((0.98, 1.54), (0.98, 1.38), color="muted", width=0.7)
    mid(c, 1.52, 2.3, ["in the mirror", "a left one"])
    c.segment((1.98, 2.24), (2.6, 2.1), color="muted", width=0.7)
    mid(c, 3.34, 0.9, "a right glove")
    c.segment((2.88, 0.92), (2.7, 1.0), color="muted", width=0.7)
    mid(c, 4.62, 2.32, "an empty chair")
