"""A1, Chapter 15, fig:a1-15-into-the-crab (section 2). From a swimming larva to roots in a crab, after Hoeg and others 2012."""

import numpy as np

from _a1_15 import CODE, GUEST, SKIN, at, crab_below, cypris, oval, say, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 2.2
SKY = 0.0


def skin(c):
    """The skin of the crab with the tissue under it."""
    c.polygon([(-0.63, -0.75), (0.63, -0.75), (0.63, -0.17), (-0.63, -0.17)], fill=SKIN, color=None)
    c.polygon([(-0.63, -0.17), (0.63, -0.17), (0.63, -0.09), (-0.63, -0.09)], fill=tint("muted", 0.35), color="ink", width=0.6)


def bag(c, down):
    """The small bag on the skin; `down` is how far the needle reaches under y = 0."""
    c.path([(0.0, -0.10), (0.0, 0.10)], color="ink", width=2.4)
    c.polygon(oval(0, -0.075, 0.12, 0.022), fill="ink", color=None)
    c.spline([(-0.16, 0.10), (-0.25, 0.28), (-0.16, 0.46), (0.0, 0.52), (0.16, 0.46), (0.25, 0.28), (0.16, 0.10), (0.0, 0.04)], closed=True, fill="white", color="ink", width=0.9)
    top = 0.34 if down < 0.05 else 0.16
    c.polygon([(-0.045, top), (0.045, top), (0.03, 0.07 - down), (0.0, 0.0 - down), (-0.03, 0.07 - down)], fill="white", color="ink", width=0.8)


@figure("a1-15-into-the-crab", size=(W, H), aspect="equal", panels=PANELS, cols=4,
        alt="Four pictures: a larva with a smooth case stands with its feelers on the skin of a crab; a small bag with a needle inside is glued to the skin; the needle goes through the"
            " skin and a soft dark body leaves it; dark threads run through a whole crab from a sac under its tail.")
def strip(a, b, c, d):
    for k in (a, b, c, d):
        k.view(-0.63, 0.63, -0.75, 0.98)
    skin(a)
    cypris(a, -0.04, 0.38, 1.05, angle=-14, fill=tint(GUEST, 0.65))
    say(a, 0, 0.86, "larva")
    say(a, 0, -0.48, "crab")
    a.caption = "landing"
    skin(b)
    bag(b, 0.0)
    b.polygon(oval(0, 0.385, 0.075, 0.05), fill=GUEST, color="ink", width=0.5)
    say(b, 0, 0.86, "needle inside")
    b.path([(0.12, 0.74), (0.02, 0.27)], color="ink", width=0.6)
    b.caption = "2 days"
    skin(c)
    bag(c, 0.30)
    q = sh.spline(np.array([(0.0, 0.14), (0.0, -0.10), (0.0, -0.27), (0.07, -0.38), (0.20, -0.42), (0.33, -0.50)]), n=8)
    t = np.linspace(0, 1, len(q))
    c.polygon(sh.tube(q, 0.028 + 0.085 * np.clip((t - 0.5) / 0.3, 0, 1) * np.clip((1.02 - t) / 0.12, 0, 1) ** 0.5), fill=GUEST, color=None)
    say(c, 0, 0.86, "a soft body")
    say(c, 0, 0.68, "goes in")
    c.caption = "half a minute"
    crab_below(d, 0, 0.02, 0.74, roots=True, width=0.7)
    say(d, 0, 0.86, "roots and sac")
    d.caption = "months later"
