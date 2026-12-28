"""E1, Chapter 1, fig:e1-01-mustard-seeds. The seeds of 1997 and 2004 grown side by side: the plan, and the mean number
of days to the first flower. The means and standard errors are those of Table 1 of Franks, Sim and Weis 2007, long season
treatment. Plan not to scale."""

from _e1_01 import CODE, mustard, oval, w  # noqa: F401
from bhb.figlib import figure, tint

WET = [(58.8, 0.87), (54.1, 0.87), (50.1, 0.86)]
DRY = [(42.8, 0.87), (42.1, 0.87), (41.0, 0.87)]


def packet(c, x, y, year):
    c.polygon([(x - 0.75, y - 0.5), (x + 0.75, y - 0.5), (x + 0.75, y + 0.5), (x - 0.75, y + 0.5)], fill="white",
              color="ink", width=0.9)
    c.text((x, y + 0.14), year, pos="center")
    for d in (-0.3, 0, 0.3):
        c.spline(oval(x + d, y - 0.3, 0.08, 0.06), color=None, closed=True, fill="ink")


@figure("e1-01-mustard-seeds", size=(w(1), 3.1), panels=2, cols=2, ratios=(1.0, 1.25), aspect="auto",
        alt="Two panels. In the left panel two seed packets, marked 1997 and 2004, each lead by an arrow to parents"
            " grown in one greenhouse, and from there to young plants in one greenhouse; the plant from 2004 is in"
            " flower and the plant from 1997 is still in bud. In the right panel a graph shows the mean days to the"
            " first flower for seeds of 1997, for the cross, and for seeds of 2004. At the wet site the mean falls from"
            " 58.8 to 54.1 to 50.1 days. At the dry site it falls from 42.8 to 42.1 to 41.0 days.")
def mustard_seeds(a, b):
    a.view(-1.0, 5.0, -1.35, 7.2)
    for x, year, opened in ((0.6, "1997", False), (3.4, "2004", True)):
        packet(a, x, 6.4, year)
        a.arrow((x, 5.75), (x, 4.95), color="ink", width=0.9)
        a.arrow((x, 3.45), (x, 2.6), color="ink", width=0.9)
        mustard(a, x, -0.05, h=1.9, open_flowers=opened)
    a.rounded_rect(-0.85, 3.6, 4.85, 4.8, 0.2, color="muted", width=0.8, fill=tint("ink", 0.92))
    a.text((2.0, 4.2), "parents, one greenhouse", pos="center")
    a.segment((-0.8, -0.05), (4.8, -0.05), color="ink", width=1.0)
    a.text((2.0, -0.7), "young, one greenhouse", pos="center")
    a.caption = "the plan"
    b.axes(0, 4, 36, 62, xlabel="", ylabel="", xticks=[], yticks=[40, 45, 50, 55, 60], origin=(0, 36), zero="",
           over=0.01)
    for rows, colour, dash, hollow in ((WET, "series1", "solid", False), (DRY, "series3", "dashed", True)):
        pts = [(0.7 + 1.3 * k, m) for k, (m, _) in enumerate(rows)]
        b.polyline(pts, color=colour, width=1.2, dash=dash)
        for (x, m), (_, e) in zip(pts, rows):
            b.segment((x, m - e), (x, m + e), color=colour, width=0.9)
            b.point((x, m), color=colour, hollow=hollow, r=2.2)
    b.text((2.3, 56.6), "wet site", pos="right", color="series1")
    b.text((2.3, 44.6), "dry site", pos="right", color="series3")
    for k, t in enumerate(("1997", "cross", "2004")):
        b.text((0.7 + 1.3 * k, 34.3), t, pos="center")
    b.text((0.0, 64.2), "days to the first flower", pos="right")
    b.caption = "the result"
