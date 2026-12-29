"""F9, Chapter 2, fig:f9-02-galen-scheme. The two kinds of blood in Galen's system, after the summary of 1901. Dashed: the
step that nobody had seen."""

from _f9_02 import CODE, box, rect, w, words  # noqa: F401
from bhb.figlib import figure


@figure("f9-02-galen-scheme", size=(w(1), 2.7), aspect="equal",
        alt="A scheme of boxes and arrows. Food leads to the liver. A dark line with two arrowheads joins the liver "
            "and a tall box named all parts: veins, forward and back. Another arrow leads from the liver to the right "
            "side of the heart. A dashed red arrow goes from there through a thick wall to the left side, where air "
            "comes in from the lungs. A red line with two arrowheads joins the left side and all parts: arteries, "
            "forward and back.")
def scheme(c):
    c.view(0, 15.87, 0, 8.1)
    box(c, 1.5, 7.2, 2.3, 0.95, ["food"], color="muted")
    c.arrow((1.5, 6.68), (1.5, 5.0), color="muted", width=1.3)
    box(c, 1.5, 4.4, 2.3, 1.1, ["liver"], color="ink")
    c.arrow((2.7, 4.4), (4.0, 4.4), color="ink", width=1.8)
    rect(c, 4.1, 3.3, 6.7, 5.5)
    rect(c, 7.5, 3.3, 10.1, 5.5)
    rect(c, 6.7, 3.1, 7.5, 5.7, fill="muted")
    words(c, 5.4, 5.05, ["right side"], color="ink")
    words(c, 8.8, 5.05, ["left side"], color="ink")
    c.segment((5.5, 3.95), (8.3, 3.95), color="accent", width=1.8, dash="dashed")
    c.arrow((8.3, 3.95), (8.75, 3.95), color="accent", width=1.8)
    words(c, 8.8, 7.45, ["air from the lungs"])
    c.arrow((8.8, 7.05), (8.8, 5.6), color="muted", width=1.3)
    c.rounded_rect(13.7, 0.5, 15.7, 6.0, 0.12, color="ink", fill="white", width=1.0)
    words(c, 14.7, 3.3, ["all", "parts"], color="ink")
    c.arrow((11.9, 4.2), (13.65, 4.2), color="accent", width=2.0)
    c.arrow((11.9, 4.2), (10.15, 4.2), color="accent", width=2.0)
    words(c, 11.9, 5.1, ["arteries,", "forward and back"])
    c.path([(8.0, 1.2), (1.5, 1.2), (1.5, 3.8)], color="ink", width=2.0, arrow="->")
    c.arrow((8.0, 1.2), (13.65, 1.2), color="ink", width=2.0)
    words(c, 7.6, 1.75, ["veins, forward and back"])
