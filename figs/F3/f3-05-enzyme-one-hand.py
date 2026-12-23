"""F3, Chapter 5, fig:enzyme-one-hand. An enzyme reads a hand by three points of contact. One enantiomer sets all
three groups on their matching sites and binds. Its mirror image can reach only two, so it does not bind. This is why
one hand of a molecule works in the cell and the other does not (the three-point rule)."""

import math

from _f3_05 import w  # noqa: F401
from bhb.figlib import figure


def shape(c, kind, p, s=0.17, fill="light", color="ink"):
    x, y = p
    if kind == "circle":
        c.circle(p, s, fill=fill, color=color, width=1.1)
    elif kind == "square":
        c.polygon([(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)],
                  fill=fill, color=color, width=1.1)
    else:                                   # triangle
        pts = [(x + s * math.cos(math.radians(a)), y + s * math.sin(math.radians(a)))
               for a in (90, 210, 330)]
        c.polygon(pts, fill=fill, color=color, width=1.1)


SITES = [("circle", -0.8), ("triangle", 0.0), ("square", 0.8)]


def scene(c, ox, mirror):
    # the enzyme surface
    c.rounded_rect(ox - 1.15, -1.5, ox + 1.15, -0.95, 0.12, fill="light", color="muted", width=1.0)
    for kind, dx in SITES:
        shape(c, kind, (ox + dx, -0.78), fill="white")
    # the stereocentre above
    o = (ox, 0.75)
    c.circle(o, 0.08, fill="ink", color="ink", width=0.8)
    groups = SITES if not mirror else [("square", -0.8), ("triangle", 0.0), ("circle", 0.8)]
    for i, (kind, dx) in enumerate(groups):
        reach = not (mirror and i == 0)     # the mirror form cannot set its first group down
        gy = -0.4 if reach else 0.55
        gx = ox + dx if reach else ox + dx - 0.25
        c.segment(o, (gx, gy), color="ink", width=1.2)
        shape(c, kind, (gx, gy), fill="light")
        if reach:
            c.segment((ox + dx, gy - 0.2), (ox + dx, -0.6), color="muted", width=0.7, dash="dotted")
        else:
            c.text((gx - 0.05, gy + 0.3), "cannot reach", pos="above", size="footnotesize", color="accent")


@figure("f3-05-enzyme-one-hand", size=(w(1), 2.9),
        alt="Two scenes. In each a block at the bottom is the enzyme surface, with three binding sites shaped as a"
            " circle, a triangle and a square. Above sits a molecule with three matching groups on one carbon. On the"
            " left all three groups rest on their matching sites and the molecule binds. On the right the molecule is"
            " the mirror image; two groups match but the third cannot reach its site, so it does not bind.")
def enzyme_one_hand(c):
    scene(c, -1.95, mirror=False)
    scene(c, 1.95, mirror=True)
    c.text((-1.95, -1.9), "one hand fits: binds", pos="below")
    c.text((1.95, -1.9), "mirror hand: does not bind", pos="below")
