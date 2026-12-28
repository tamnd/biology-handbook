"""L5, Chapter 11, fig:l5-11-breathing (03-three-ways-to-breathe.md). Tube, bubble and gills."""

from _l5_11 import CODE, SHADE, STEM, WATER, line, mayfly, mosquito, oarbug, put, say, w  # noqa: F401
from bhb.figlib import figure

TOP = 1.86


def water(p):
    p.view(0, 1.6, 0, 2.15)
    p.polygon([(0.02, 0.03), (1.58, 0.03), (1.58, TOP), (0.02, TOP)], fill=WATER, color=None)
    p.path([(0.02, TOP), (1.58, TOP)], color="water", width=2.0)


@figure("l5-11-breathing", size=(w(1), 2.45), panels=3,
        alt="Three panels under one line of water. Panel a, tube: a mosquito larva hangs head down, and a short tube at its tail reaches the surface. Panel b, bubble: a"
            " backswimmer lies on its back below the surface, with a silvery layer of air drawn in blue along its belly. Panel c, gills: a mayfly larva sits on a stem far below"
            " the surface, with seven pairs of small leaf-shaped gills along its body and three tail threads.")
def breathing(p1, p2, p3):
    for p in (p1, p2, p3):
        water(p)
    mosquito(p1, put(0.62, TOP - 0.65, 1.30, 0), 1.4)
    say(p1, 1.18, 1.62, "air tube", "center", "accent")
    p1.path([(0.90, 1.63), (0.67, 1.68)], color="accent", width=0.9)
    say(p1, 1.16, 0.62, "head")
    p1.path([(0.97, 0.63), (0.60, 0.66)], color="ink", width=0.7)
    p1.caption = "tube"
    oarbug(p2, put(0.78, 1.02, 1.22, 0), True, True, 1.3)
    say(p2, 0.98, 0.52, "air on the belly", "center", "accent")
    p2.path([(1.02, 0.62), (0.98, 1.14)], color="accent", width=0.9)
    p2.caption = "bubble"
    p3.path([(0.60, 0.04), (0.66, 0.80), (0.60, 1.66)], color=STEM, width=4.0)
    mayfly(p3, put(0.63, 0.92, 1.12, 4), 1.4, gill=SHADE)
    say(p3, 1.20, 0.52, "gills", "center", "accent")
    p3.path([(1.10, 0.60), (0.80, 0.92)], color="accent", width=0.9)
    p3.caption = "gills"
