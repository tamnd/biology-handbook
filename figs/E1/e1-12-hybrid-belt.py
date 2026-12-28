"""E1, Chapter 12, fig:e1-12-hybrid-belt (07-when-two-forms-meet-again.md). Panel a: the calculated share of the hill form
across the belt near Cracow, width 6.15 km (refs/szymura1986.yaml), and an example of a belt that spreads. Panel b: three
outcomes."""

from _e1_12 import CODE, FAINT, GREY, WARM, cross_flow, frame, w, words  # noqa: F401
from bhb.figlib import figure

WIDTH = 6.15
FREE = 40.0      # an example, not a measurement


@figure("e1-12-hybrid-belt", size=(w(1), 2.85), panels=2, aspect="equal", share=False, ratios=(1.62, 1),
        alt="Two panels. Panel a: a graph of the share of the hill form of a gene against the distance across the belt,"
            " from minus 20 to 20 kilometres. A curve stays near 0 on the left, rises steeply within about 6 kilometres"
            " around 0, and stays near 1 on the right. A shaded strip marks the 6 kilometres. A dashed second curve,"
            " marked if hybrids did well, rises much more slowly over the whole width. Panel b: three small pairs of"
            " shapes for three outcomes: two circles with a narrow shaded strip between them, marked a belt stays; two"
            " circles and an arrow to one circle, marked one species again; and two circles that move apart, marked a"
            " stronger barrier.")
def hybrid_belt(a, b):
    a.view(0, 8.0, 0, 6.0)
    f = frame(a, (-20, 20), (0, 1), (1.0, 1.15, 7.7, 5.1), [-20, -10, 0, 10, 20], [0, 0.5, 1],
              xname="kilometres from the middle", yname="share of the hill form", yticklabels=["0", "0.5", "1"])
    p, q = f(-WIDTH / 2, 0), f(WIDTH / 2, 1)
    a.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill=FAINT, color=None, layer=0)
    xs = [-20 + 0.25 * k for k in range(161)]
    a.path([f(x, cross_flow(x, FREE)) for x in xs], color="muted", width=1.3, dash="dashed")
    a.path([f(x, cross_flow(x, WIDTH)) for x in xs], color="accent", width=1.8)
    x, y = f(6.5, 0.41)
    words(a, x, y, "if hybrids", pos="right")
    words(a, x, y - 0.42, "did well", pos="right")
    a.caption = "the belt of the toads"
    b.view(0, 4.9, 0, 6.0)
    r = 0.55
    y = 5.2
    b.circle((1.75, y), r, fill=WARM, width=0.8)
    b.circle((3.15, y), r, fill=GREY, width=0.8)
    b.polygon([(2.33, y - 0.6), (2.57, y - 0.6), (2.57, y + 0.6), (2.33, y + 0.6)], fill="ink", color=None)
    words(b, 2.45, y - 0.9, "a belt stays")
    y = 3.25
    b.circle((0.75, y), r, fill=WARM, width=0.8)
    b.circle((1.6, y), r, fill=GREY, width=0.8)
    b.arrow((2.35, y), (3.2, y), color="ink", width=1.1)
    b.circle((3.95, y), 0.65, fill="muted", width=0.8)
    words(b, 2.45, y - 0.9, "one species again")
    y = 1.3
    b.circle((1.5, y), r, fill=WARM, width=0.8)
    b.circle((3.4, y), r, fill=GREY, width=0.8)
    b.arrow((0.85, y), (0.15, y), color="ink", width=1.1)
    b.arrow((4.05, y), (4.75, y), color="ink", width=1.1)
    b.segment((2.45, y - 0.55), (2.45, y + 0.55), color="ink", width=2.6)
    words(b, 2.45, y - 0.9, "a stronger barrier")
    b.caption = "three outcomes"
