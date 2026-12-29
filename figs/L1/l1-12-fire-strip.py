"""L1, Chapter 12, fig:l1-12-fire-strip. A forest of lodgepole pine before, in and after a fire. Our own drawing; the
panels match mech:l1-12-fire-seeds."""

from _l1_12 import ASH, CODE, SOIL, cone, flame, ground, pine, seed, seedling, snag, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4
PW, PH = 1.24, 1.92
TREES = (0.24, 0.62, 1.00)


def lens(c, opened):
    """The cone in a circle, about as large as in life."""
    c.circle((0.62, 1.56), 0.335, fill="white", color="muted", width=1.0)
    cone(c, 0.62, 1.52, 0.40, opened)


@figure("l1-12-fire-strip", size=(w(1), 2.35), panels=4, cols=4, aspect="equal",
        alt="Four panels from left to right. Panel a, the store: three green pines, with a large closed cone drawn beside them in a circle. Panel b, the fire: the same three trees as black"
            " trunks with flames in their crowns. Panel c, the cone opens: three black trunks, and in the circle a cone with its scales spread; small winged seeds fall to the ground. Panel d,"
            " the next summer: the three black trunks, and at their feet a dense row of eleven small green seedlings.")
def fire_strip(p1, p2, p3, p4):
    for p, name in ((p1, "the store"), (p2, "the fire"), (p3, "the cone opens"), (p4, "the next summer")):
        p.view(0, PW, 0, PH)
        p.caption = name
    ground(p1, 0, PW, 0.16, SOIL, deep=0.14, key="a")
    for k, x in enumerate(TREES):
        pine(p1, x, 0.15, 0.98, half=0.17, key=f"s{k}")
    lens(p1, False)
    for p in (p2, p3, p4):
        ground(p, 0, PW, 0.16, SOIL if p is p2 else ASH, deep=0.14, key="a")
        for k, x in enumerate(TREES):
            snag(p, x, 0.14, 0.92, key=f"s{k}")
    for x in TREES:
        flame(p2, x, 0.70, 0.58)
        flame(p2, x - 0.17, 0.52, 0.34)
        flame(p2, x + 0.17, 0.55, 0.34)
        flame(p2, x + 0.02, 0.15, 0.20)
    lens(p3, True)
    for x, y, a in ((0.44, 1.02, 40), (0.80, 1.06, 120), (0.43, 0.66, 20), (0.82, 0.62, 150), (0.12, 0.50, 60), (1.14, 0.42, 110), (0.44, 0.26, 10), (0.80, 0.24, 165)):
        seed(p3, x, y, 0.12, a)
    for k in range(11):
        seedling(p4, 0.10 + 0.104 * k, 0.15, 0.15 + 0.02 * (k % 3), width=0.9)
