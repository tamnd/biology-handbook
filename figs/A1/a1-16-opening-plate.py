"""A1, Chapter 16, fig:a1-16-opening-plate (index.md). Six insects at a lamp; one of them has no name. Our own drawing."""

from _a1_16 import BROWN, CODE, GREEN, beetle, bug, fly, moth, spread, tag, w, wasp  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 2.95


@figure("a1-16-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing of a window sill at night. On the left a lamp on a stand throws a pale cone of light on a white sheet."
            " Six insects sit on the sheet: a large moth, a small brown moth, a beetle, a fly, a wasp and a bug. The small"
            " brown moth has a paper label with a question mark beside it. Labels read lamp; white sheet; and name?")
def opening_plate(c):
    c.view(0, W, 0.25, 0.25 + H)
    c.polygon([(0.06, 0.5), (W - 0.06, 0.5), (W - 0.06, 3.15), (0.06, 3.15)], fill=tint("ink", 0.72), color="ink", width=0.8)
    for x, y in ((0.3, 2.9), (0.75, 2.62), (1.5, 2.95), (0.35, 1.7), (1.55, 1.05), (0.42, 1.05)):
        c.point((x, y), r=0.8, color="white")
    c.polygon([(0.0, 0.3), (W, 0.3), (W, 0.52), (0.0, 0.52)], fill=tint(BROWN, 0.45), color="ink", width=0.8)
    # the sheet and the light on it
    c.polygon([(2.0, 0.52), (5.1, 0.52), (5.1, 3.0), (2.0, 3.0)], fill="white", color="ink", width=0.9)
    c.polygon([(1.22, 2.18), (2.0, 2.62), (2.0, 0.78), (1.13, 1.96)], fill=tint("rna", 0.86), color=None)
    c.polygon([(2.02, 2.62), (4.75, 2.9), (4.98, 1.7), (4.6, 0.62), (2.02, 0.78)], fill=tint("rna", 0.93), color=None)
    # the lamp
    c.polygon([(0.55, 0.52), (1.15, 0.52), (1.05, 0.62), (0.65, 0.62)], fill="ink", color=None)
    c.path([(0.85, 0.6), (0.85, 1.55), (1.0, 2.05)], color="ink", width=2.0)
    c.polygon([(0.86, 2.18), (1.0, 2.36), (1.3, 2.26), (1.05, 1.86)], fill=tint(GREEN, 0.3), color="ink", width=0.9)
    c.rounded_rect(1.1, 0.68, 1.52, 0.9, 0.04, color=None, width=0, fill="white")
    c.text((1.31, 0.79), "\\strut lamp")
    c.text((4.55, 2.82), "\\strut white sheet", color="mutedtext")
    spread(c, 2.75, 2.2, 1.05)
    beetle(c, 2.62, 1.12, 0.6, angle=35)
    fly(c, 3.55, 0.98, 0.5, angle=150)
    wasp(c, 4.35, 2.2, 0.62, angle=20)
    bug(c, 4.55, 0.98, 0.55, angle=100)
    moth(c, 3.62, 1.68, 0.42, angle=15)
    tag(c, 4.4, 1.55, 0.62, 0.24, "name?", to=(3.72, 1.63), color="accent")
