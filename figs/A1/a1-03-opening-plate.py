"""A1, Chapter 3, fig:a1-03-opening-plate (index.md). A compost worm and a cat on one line, and two lines of the same length
from their last shared ancestor. Our own drawing, not to one scale."""

from _a1_03 import animal, line, ringed, say, time_arrow, w
from bhb.figlib import figure, tint

W, H = w(1), 3.5
TOP, XS, NODE = 1.72, (1.35, 4.05), (2.70, 0.42)


@figure("a1-03-opening-plate", size=(W, H), aspect="equal",
        alt="A compost worm on the left and a sitting cat on the right, both on one level line marked today. From each "
            "animal a line of the same length leads down. The two lines meet in one ring, marked last shared ancestor. An "
            "arrow marked time points up from the ring to today.")
def opening_plate(c):
    c.view(0, W, 0, H)
    heap = [(0.52, TOP), (0.62, TOP + 0.10), (0.95, TOP + 0.17), (1.35, TOP + 0.15), (1.80, TOP + 0.17), (2.10, TOP + 0.08), (2.20, TOP)]
    c.polygon(heap, fill=tint("ink", 0.80), color=None, width=0)
    for x, y, a in ((0.72, 0.075, 0.05), (1.02, 0.10, -0.04), (1.42, 0.07, 0.04), (1.76, 0.10, -0.05), (2.02, 0.05, 0.03)):
        c.spline([(x - 0.07, TOP + y - a), (x, TOP + y + 0.02), (x + 0.07, TOP + y + a)], color=tint("ink", 0.58), width=1.2, cap="round")
    animal(c, "worm", XS[0], TOP + 0.14, 1.35, color=tint("accent", 0.25))
    animal(c, "sitting", XS[1], TOP + 0.03, 1.42)
    line(c, (0.45, TOP), (W - 0.15, TOP), color="muted", width=1.0)
    say(c, 2.53, TOP + 0.14, "today", color="mutedtext")
    for x in XS:
        line(c, (x, TOP), NODE, width=2.0)
    ringed(c, NODE, 0.085)
    say(c, NODE[0], 0.17, "last shared ancestor")
    say(c, NODE[0], 1.32, "the same time", color="accent")
    time_arrow(c, (0.25, NODE[1]), (0.25, TOP), "time", "right", at=(0.30, 1.02))
