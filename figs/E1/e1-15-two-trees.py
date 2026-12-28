"""E1, Chapter 15, fig:e1-15-two-trees (06-plant-poisons-and-trees-in-step.md). Two trees face to face, with splits in step
and with a jump to another host. The species are made up."""

from _e1_15 import CODE, half_tree, w  # noqa: F401
from bhb.figlib import figure

PANELS = 2

W, H = 2.55, 1.95
XL, XR, TOP, HIGH = 0.85, 1.7, 1.55, 1.2


def tips(c, left, right, links):
    for k, name in enumerate("ABCD"):
        c.text((XL + 0.1, left[k][1]), name)
    for k, name in enumerate(right):
        c.text((XR - 0.1, TOP - HIGH * k / 3), name)
    for i, j, far in links:
        c.segment((XL + 0.21, TOP - HIGH * i / 3), (XR - 0.21, TOP - HIGH * j / 3), color="accent" if far else "ink",
                  width=1.5 if far else 0.9, dash="solid" if far else "dashed")
    c.text((0.45, 1.83), "\\strut hosts", color="mutedtext")
    c.text((2.1, 1.83), "\\strut partners", color="mutedtext")


@figure("e1-15-two-trees", size=(w(1), 2.45), panels=PANELS, cols=2,
        alt="Two panels with a tree of hosts A to D and a tree of partners a to d, joined by lines. In step: no line crosses. A"
            " jump: partner c is the sister of a, so the lines of b and c cross.")
def two_trees(a, b):
    joins = [(0, 1, 0.35), (2, 3, 0.55), (4, 5, 0.85)]
    for c in (a, b):
        c.view(0, W, 0, H)
    host = half_tree(a, XL, TOP, 0.75, HIGH, joins)
    half_tree(a, XR, TOP, 0.75, HIGH, joins, mirror=True)
    tips(a, host, "abcd", [(k, k, False) for k in range(4)])
    a.caption = "in step"
    host = half_tree(b, XL, TOP, 0.75, HIGH, joins)
    node = half_tree(b, XR, TOP, 0.75, HIGH, [(0, 1, 0.2), (4, 2, 0.45), (5, 3, 0.85)], mirror=True)
    b.circle((XR + 0.09, node[1][1]), 0.055, color="accent", fill="accent", n=20)
    b.text((XR + 0.13, node[1][1] - 0.2), "\\strut jump")
    tips(b, host, "acbd", [(0, 0, False), (1, 2, False), (2, 1, True), (3, 3, False)])
    b.caption = "a jump"
