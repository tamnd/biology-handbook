"""E4, Chapter 5, fig:e4-05-wedge-cells. How a thread of Bangiomorpha grew. Our own drawing after the description in
butterfield2000: a holdfast, a row of flat cells, and walls from the middle to the rim that make 2, 4 and 8 wedges.
The four cuts are drawn to one scale. The order of the steps is inferred from threads of different lengths."""

from _e4_05 import cut, red_thread, w
from bhb.figlib import figure, tint

W, H = w(1), 3.1


@figure("e4-05-wedge-cells", size=(W, H), aspect="equal",
        alt="On the left a thread stands on a line: a foot, a row of flat cells and a wider part with divided cells. On the right four "
            "round cuts in a row: one cell, two halves, four quarters, eight wedges. The newest walls are dark and thick.")
def wedge_cells(c):
    c.view(0, W, 0, H)
    c.segment((0.10, 0.20), (1.30, 0.20), color="muted", width=1.6)
    red_thread(c, 0.62, 0.20, 2.72, 0.115, tall=0.072, wide_from=0.52, wide_half=0.20)
    y = 1.62
    xs, rs = (1.88, 2.78, 3.74, 4.78), (0.25, 0.29, 0.33, 0.40)
    new = ((), (90, 270), (0, 180), (45, 135, 225, 315))
    for k, (x, r) in enumerate(zip(xs, rs)):
        cut(c, x, y, r, (1, 2, 4, 8)[k], new=new[k], width=1.0)
        c.text((x, y - 0.58), ("1 cell", "2 halves", "4 quarters", "8 wedges")[k], pos="center")
        if k:
            c.arrow((xs[k - 1] + rs[k - 1] + 0.07, y), (x - r - 0.07, y), color="ink", width=0.9)
    c.segment((0.76, 1.10), (1.88, 1.35), color="muted", width=0.7, dash="dashed")
    c.path([(0.82, 1.92), (1.40, 2.20), (3.20, 2.20), (3.70, 1.97)], color="muted", width=0.7, dash="dashed")
    c.path([(0.86, 2.55), (4.30, 2.55), (4.72, 2.05)], color="muted", width=0.7, dash="dashed")
    c.text((0.98, 0.42), "the foot", pos="right")
    c.text((1.60, 2.70), "the wide part, seen from its end", pos="right")
    c.text((1.60, 0.62), "dark lines: the newest walls", pos="right")
