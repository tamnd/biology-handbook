"""F5, Chapter 11, fig:f5-11-squid-axon (01-a-squid-with-a-giant-nerve.md). (a) The animal with its two fans of nerves.
(b) A piece of the axon beside a pencil lead, both at the scale of one inch for one millimetre."""

import math

from _f5_11 import CODE, sheet, squid, w, words  # noqa: F401
from bhb.figlib import figure, tint

SIZE = (w(1), 3.55)


def rod(c, x0, x1, y, r, color="ink", fill=None, width=1.0, cut=True):
    """A round rod that lies level, with its right end seen a little from the side."""
    def rim(x, a0, a1):
        return [(x + 0.3 * r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in range(a0, a1 + 1, 6)]
    c.polygon([*rim(x0, 90, 270), (x1, y - r), (x1, y + r)], color=None, fill=fill)
    c.path([(x1, y + r), *rim(x0, 90, 270), (x1, y - r)], color=color, width=width)
    c.polygon(rim(x1, 0, 354), color=color, width=width, fill="white" if cut else fill)


@figure("f5-11-squid-axon", size=SIZE,
        alt="Panel a: a squid 60 centimetres long, seen from above, arms and tentacles on the left, fins on the right. In"
            " the mantle, nerves spread like a fan from two points, and the thickest runs to the rear. Panel b: a piece"
            " of the axon, 0.5 millimetres thick, beside a pencil lead of the same thickness. A glass tube 0.1"
            " millimetres thick lies inside the axon and is joined to a meter, whose other end is in the sea water.")
def squid_axon(c):
    sheet(c, *SIZE)
    words(c, 0.0, 3.3, "(a)", pos="right")
    at = squid(c, 0.25, 2.55, 3.9, width=0.9, nerves=1.0)
    c.path([at([(0.44, 0.045)])[0], (1.72, 3.14)], color="muted", width=0.5)
    words(c, 1.75, 3.24, "a fan of nerves")
    c.path([at([(0.72, 0.036)])[0], (3.42, 3.26)], color="muted", width=0.5)
    words(c, 3.46, 3.3, "the thickest one", pos="right")
    c.segment((4.5, 2.2), (5.15, 2.2), width=1.4)
    words(c, 4.82, 2.05, "10 cm")
    # (b): one inch is one millimetre
    words(c, 0.0, 1.62, "(b)", pos="right")
    c.rounded_rect(1.0, 0.33, 4.35, 1.53, 0.1, color="light", width=0.8, fill=tint("series1", 0.95))
    words(c, 4.28, 1.4, "sea water", pos="left", color="mutedtext")
    rod(c, 1.2, 3.05, 0.88, 0.25, color="series1", fill=tint("series1", 0.8), width=1.1)
    c.path([(1.75, 0.92), (0.55, 0.92)], color="ink", width=8.2)
    c.path([(1.76, 0.92), (0.54, 0.92)], color="white", width=6.8)
    words(c, 2.4, 0.9, "the axon")
    c.path([(0.62, 0.92), (0.36, 0.92), (0.36, 0.72)], width=0.8)
    c.circle((0.36, 0.52), 0.2, width=1.0, fill="white")
    c.text((0.36, 0.52), "mV", size="footnotesize")
    c.path([(0.36, 0.32), (0.36, 0.12), (1.45, 0.12), (1.45, 0.52)], width=0.8)
    c.path([(1.45, 0.4), (1.45, 0.52)], width=2.2)
    c.path([(1.66, 0.97), (1.78, 1.25)], color="muted", width=0.5)
    words(c, 1.8, 1.34, "a glass tube")
    rod(c, 4.62, 5.02, 0.88, 0.25, color="ink", fill=tint("ink", 0.55), cut=False)
    words(c, 4.85, 0.46, "a pencil")
    words(c, 4.85, 0.3, "lead")
    for y in (0.63, 1.13):
        c.path([(3.2, y), (3.52, y)], color="muted", width=0.5)
    c.arrow((3.42, 0.63), (3.42, 1.13), both=True, color="muted", width=0.6)
    words(c, 3.58, 0.88, "0.5 mm", pos="right")
