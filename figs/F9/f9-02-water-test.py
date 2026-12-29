"""F9, Chapter 2, fig:f9-02-water-test. The two runs of Harvey's experiment of 1651, as schemes after his letter."""

from _f9_02 import CODE, box, drop, rect, w, words  # noqa: F401
from bhb.figlib import figure, tint

WATER = tint("accent", 0.75)
RX0, RX1, LX0, LX1 = 2.1, 4.0, 4.7, 6.6
Y0, Y1 = 0.5, 3.0


@figure("f9-02-water-test", size=(w(1), 2.75), panels=2, cols=2, aspect="equal",
        alt="Two schemes, each with two rooms, a thick wall between them, the lungs above and a bladder of water at "
            "the left. In scheme a, dark bars close the vessels to the lungs. The water goes into the right room, "
            "which bulges, and nothing leaves the hole in the left room. In scheme b the water goes up into the lungs "
            "and down into the left room, and red drops leave the hole.")
def runs(a, b):
    for c, one in ((a, True), (b, False)):
        c.view(0, 7.75, 0, 6.9)
        box(c, 4.35, 5.95, 4.5, 1.0, ["lungs"], color="ink")
        c.circle((0.85, 1.9), 0.72, color="ink", width=1.2, fill=WATER)
        words(c, 0.85, 0.75, ["water"], color="ink")
        for x in ((RX0 + RX1) / 2, (LX0 + LX1) / 2):
            c.segment((x - 0.2, Y1), (x - 0.2, 5.45), color="ink", width=1.0)
            c.segment((x + 0.2, Y1), (x + 0.2, 5.45), color="ink", width=1.0)
            if one:
                rect(c, x - 0.45, 4.1, x + 0.45, 4.35, fill="ink")
        if one:
            c.spline([(RX0 + 0.05, Y0), (RX0 - 0.3, 1.75), (RX0 + 0.05, Y1), (3.05, Y1 + 0.2), (RX1, Y1), (RX1, 1.75),
                      (RX1, Y0), (3.05, Y0 - 0.2)], color="ink", width=1.1, closed=True, fill=WATER)
        else:
            rect(c, RX0, Y0, RX1, Y1)
        rect(c, LX0, Y0, LX1, Y1, fill="white" if one else WATER)
        c.segment((LX1, 1.0), (LX1, 1.4), color="white", width=3.0)
        rect(c, RX1, Y0 - 0.15, LX0, Y1 + 0.15, fill="muted")
    a.arrow((1.57, 1.9), (2.75, 1.9), color="accent", width=2.0)
    a.caption = "ways to the lungs tied"
    b.path([(0.85, 2.62), (0.85, 5.95), (2.05, 5.95)], color="accent", width=2.0, arrow="->")
    x = (LX0 + LX1) / 2
    b.arrow((x, 5.4), (x, 2.2), color="accent", width=2.0)
    for dx, dy in ((0.3, 1.05), (0.62, 0.75), (0.8, 0.25)):
        drop(b, LX1 + dx, dy, 0.13, "accent", width=0.7)
    b.caption = "ways to the lungs open"
