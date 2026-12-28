"""L5, Chapter 14, fig:l5-14-opening-plate (index.md). A hedge and a fence along one lane, with a stretch of 5 m marked on
each. Our own drawing."""

from _l5_14 import BLUE, CODE, GREEN, WOOD, bracket, fence, hedge, lines, person, tree, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.1
FOOT, TALL = 1.2, 0.78


@figure("l5-14-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing of a lane. On the left runs a clipped hedge, on the right a wire fence between posts. A bracket under"
            " the hedge and a bracket under the fence each mark a stretch of 5 m. Two people stand in front, one with a"
            " notebook. Labels read hedge, fence, and 5 m twice.")
def opening_plate(c):
    c.view(0, W, 0, H)
    c.polygon([(0, 1.5), (W, 1.5), (W, H), (0, H)], fill=tint(BLUE, 0.88), color=None)
    c.polygon([(0, FOOT - 0.12), (W, FOOT - 0.12), (W, 1.6), (0, 1.6)], fill=tint(GREEN, 0.75), color=None)
    c.polygon([(0, 0), (W, 0), (W, FOOT - 0.12), (0, FOOT - 0.12)], fill=tint("ink", 0.88), color=None)
    c.segment((0, FOOT - 0.12), (W, FOOT - 0.12), color="ink", width=0.7)
    for x, s in ((0.45, 1.65), (4.42, 1.4), (5.42, 1.6)):
        tree(c, x, 1.4, s)
    hedge(c, -0.1, 2.42, FOOT, TALL)
    fence(c, 2.72, 5.5, FOOT, TALL, posts=5)
    for x, y in ((0.3, 1.72), (0.62, 1.42), (0.95, 1.8), (1.25, 1.55), (1.6, 1.78), (1.88, 1.4), (2.15, 1.7)):
        for a, b in ((0.02, 0), (-0.02, 0), (0, 0.02), (0, -0.02)):
            c.circle((x + a, y + b), 0.018, color="ink", width=0.25, fill="white", n=10)
    bracket(c, 0.08, 2.02, 0.85)
    bracket(c, 3.27, 5.21, 0.85)
    c.text((1.0, 0.68), "\\strut 5 m", color="accent")
    c.text((4.24, 0.68), "\\strut 5 m", color="accent")
    person(c, 2.3, 0.2, 1.3, tint(BLUE, 0.35))
    person(c, 2.8, 0.12, 1.36, tint(WOOD, 0.55), book=True)
    c.text((1.6, 2.2), "\\strut hedge")
    c.text((2.95, 2.2), "\\strut fence")
