"""F5, Chapter 1, fig:f5-01-two-maps (01-a-wrong-map-that-works.md). A made-up city with two train lines and ten stations:
each station at its true place, and the map on the wall with straight lines and equal gaps."""

from _f5_01 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 2.75


def rails(c, one, two):
    c.path(one, color="rna", width=3.4)
    c.path(two, color="plastid", width=3.6)
    c.path(two, color="white", width=1.3)


def stops(c, places, change):
    for p in places:
        c.circle(p, 0.05, color="ink", width=0.9, fill="white", n=20)
    c.circle(change, 0.075, color="ink", width=1.7, fill="white", n=24)


@figure("f5-01-two-maps", size=(W, H), aspect="equal",
        alt="Two maps of a made-up city with a river, two train lines and ten stations. Panel a, true places: the"
            " lines bend, five stations crowd in the middle, the outer ones are far away, and Mill and Park are close"
            " together. A scale bar shows 2 kilometres. Panel b, the map on the wall: the same stations in the same"
            " order on straight lines with equal gaps, with Mill and Park two stops apart.")
def two_maps(c):
    c.view(0, W, 0, H)
    pale = tint("water", 0.72)
    # (a) the true places: 0.5 in of the drawing are 2 km
    c.text((0.02, 2.63), "(a)~the true places", pos="right")
    c.spline([(1.85, 2.42), (1.72, 2.0), (1.95, 1.55), (1.78, 1.05), (1.5, 0.75), (1.55, 0.05)], color=pale, width=8)
    c.text((1.62, 0.2), "river", color="mutedtext", pos="right")
    hub, mill, park = (1.3, 1.45), (1.2, 1.2), (1.4, 1.2)
    one = [(0.12, 0.62), (0.62, 0.86), mill, hub, (1.52, 1.63), (2.42, 2.2)]
    two = [(0.3, 2.28), (1.08, 1.68), hub, park, (2.3, 0.55)]
    rails(c, one, two)
    stops(c, one[:3] + one[4:] + two[:2] + two[3:], hub)
    c.text((1.14, 1.25), "Mill", pos="left")
    c.text((1.46, 1.24), "Park", pos="right")
    c.path([(0.1, 0.27), (0.1, 0.2), (0.6, 0.2), (0.6, 0.27)], color="ink", width=0.9)
    c.text((0.35, 0.33), "2~km")
    # (b) the map on the wall: equal gaps
    c.text((2.85, 2.63), "(b)~the map on the wall", pos="right")
    g, d = 0.42, 0.297
    hub = (4.21, 1.4)
    c.path([(4.84, 2.35), (4.84, 1.17), (4.47, 0.77), (3.3, 0.77), (3.0, 0.45), (3.0, 0.05)], color=pale, width=8)
    one = [(hub[0] + g * k, hub[1]) for k in (-3, -2, -1, 0, 1, 2)]
    two = [(hub[0] - 2 * d, hub[1] + 2 * d), (hub[0] - d, hub[1] + d), hub, (hub[0], hub[1] - g), (hub[0], hub[1] - 2 * g)]
    rails(c, one, two)
    stops(c, one[:3] + one[4:] + two[:2] + two[3:], hub)
    c.text((3.79, 1.24), "Mill")
    c.text((4.14, 1.0), "Park", pos="left")
    c.text((4.25, 1.6), "change", pos="right")
