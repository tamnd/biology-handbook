"""E1, Chapter 5, fig:e1-05-parent-offspring. Beak depth of parents and grown offspring of Geospiza fortis on Daphne
Major. The values were read off Fig. 1 of Boag 1983 by Stratton 2011 (20 families of 1976, 17 of 1978). The two straight
lines are the least-squares lines of these points."""

from _e1_05 import CODE, frame, w  # noqa: F401
from bhb.figlib import figure

Y76 = [(8.2, 8.0), (8.3, 7.8), (8.4, 8.2), (9.3, 7.8), (8.9, 8.3), (8.8, 8.6), (9.9, 8.7), (10.9, 8.8), (9.1, 8.9),
       (9.1, 9.0), (9.3, 9.2), (9.2, 9.5), (9.7, 9.2), (9.4, 9.7), (9.7, 9.7), (9.9, 9.6), (10.4, 9.8), (10.0, 9.9),
       (10.2, 10.1), (10.7, 10.9)]
Y78 = [(8.9, 8.9), (9.0, 9.4), (9.6, 9.2), (9.1, 9.5), (9.5, 9.5), (9.8, 9.5), (10.1, 9.6), (9.5, 10.0), (9.6, 9.9),
       (9.9, 9.8), (10.0, 10.0), (10.2, 10.2), (10.1, 10.4), (10.4, 10.2), (10.6, 10.4), (10.6, 10.5), (10.3, 10.9)]


def line(pts):
    n = len(pts)
    mx, my = sum(p[0] for p in pts) / n, sum(p[1] for p in pts) / n
    s = sum((x - mx) * (y - my) for x, y in pts) / sum((x - mx) ** 2 for x, _ in pts)
    return s, my - s * mx


@figure("e1-05-parent-offspring", size=(w(0.9), 3.3), aspect="auto",
        alt="A scatter plot. Across: mean beak depth of the two parents, from 8 to 11 millimetres. Up: mean beak depth"
            " of the offspring, from 7.5 to 11 millimetres. Twenty hollow dots for 1976 and seventeen filled dots for"
            " 1978 both rise from lower left to upper right. A straight line runs through each set. The two lines are"
            " almost parallel, and the line of 1978 lies about half a millimetre above the line of 1976.")
def parent_offspring(c):
    frame(c, (8, 11), (7.5, 11), "mean beak depth of the two parents (mm)", "mean beak depth of the offspring (mm)",
          xticks=(8, 9, 10, 11), yticks=(8, 9, 10, 11))
    for pts, color, hollow, x0, name in ((Y76, "ink", True, 8.1, "1976"), (Y78, "accent", False, 8.8, "1978")):
        s, k = line(pts)
        c.segment((x0, s * x0 + k), (11, s * 11 + k), color=color, width=1.2, dash="dashed" if hollow else "solid")
        c.text((11, s * 11 + k), name, pos="right", gap=3, color=color)
        for p in pts:
            c.point(p, color=color, r=2.2, hollow=hollow)
