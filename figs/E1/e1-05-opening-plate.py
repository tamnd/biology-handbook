"""E1, Chapter 5, fig:e1-05-opening-plate. Two medium ground finches with a thin and a thick beak, each over the seeds
that it can open. Our own drawing; the difference in the beak is larger than it is in life."""

from _e1_05 import CODE, finch_head, fruit, w  # noqa: F401
from bhb.figlib import figure, tint


def depth_mark(c, top, bot, x):
    """Two short lines at the top and the bottom of the base of the beak, and the double arrow between them."""
    for p in (top, bot):
        c.segment((p[0] + 0.02, p[1]), (x + 0.14, p[1]), color="ink", width=0.6, dash="dashed")
    c.path([(x, bot[1]), (x, top[1])], color="ink", width=0.9, arrow="<->")


@figure("e1-05-opening-plate", size=(w(1), 3.1), aspect="equal",
        alt="Two drawings of the head of a brown ground finch, side by side, both looking to the right. The left bird"
            " has a thin beak, and two short lines with an arrow between them mark its small depth at the base. Below"
            " it lie five small round seeds. The right bird has a thick beak, and the same kind of marks show a larger"
            " depth. Below it lies one large woody fruit with spines. Words under the left bird say thin beak, small"
            " soft seeds. Words under the right bird say thick beak, large hard seeds.")
def opening_plate(c):
    for x, depth, beak, seeds in ((2.0, 0.52, "thin beak", "small soft seeds"),
                                  (7.6, 1.05, "thick beak", "large hard seeds")):
        top, bot = finch_head(c, x, 4.0, s=1.35, depth=depth)
        mark = x + 1.35 * 2.2
        depth_mark(c, top, bot, mark)
        c.text((mark, top[1]), "beak depth", pos="above", gap=5)
        c.text((x + 0.35, 2.05), beak, pos="center")
        c.text((x + 0.35, 0.0), seeds, pos="center")
    for dx, dy in ((-0.85, 0.0), (-0.4, 0.22), (0.05, -0.04), (0.45, 0.24), (0.9, 0.02)):
        c.circle((2.35 + dx, 0.95 + dy), 0.13, fill=tint("ink", 0.7), color="ink", width=0.7)
    fruit(c, 7.95, 1.02, r=0.42)
