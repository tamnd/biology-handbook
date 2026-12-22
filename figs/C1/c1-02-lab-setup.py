"""C1, Chapter 2, fig:lab-setup. How to take the picture: the onion, the slide, and the phone with a lamp.
Not to scale."""

import numpy as np

from bhb.figlib import FULL, figure, tint
from bhb.figlib import bio

from _c1_02 import CODE, LIVING, MEMBRANE, STORE  # noqa: F401


def onion(c):
    """An onion cut from top to root, with the third fleshy scale coloured and a small sample square marked."""
    out = [(0, 11), (3, 9.5), (6, 5), (6.5, -1), (4, -6), (0, -7.5), (-4, -6), (-6.5, -1), (-6, 5), (-3, 9.5)]
    c.spline(out, color="ink", width=1.0, closed=True, fill=tint(MEMBRANE, 0.3))
    for k, f in enumerate((5.0, 4.0, 3.0, 2.0)):        # the fleshy scales, nested
        col = tint(LIVING, 0.55) if k == 2 else "white"
        c.spline([(x * f / 6.5, y * f / 6.5 - 1) for x, y in out], color=MEMBRANE, width=0.6, closed=True, fill=col)
    c.polygon([(-3.0, 1.5), (-1.5, 1.5), (-1.5, 3.0), (-3.0, 3.0)], color="ink", width=0.9, fill=None)
    c.path([(0, 11), (0, 13)], color="ink", width=1.4)      # the dry neck at the top
    for rx in (-1.2, 0, 1.2):                               # roots at the bottom
        c.path([(rx * 1.2, -7.5), (rx * 1.6, -9.5)], color="muted", width=0.8)
    c.label((-2.25, 3.0), "sample", pos="left", math=False, size="footnotesize")
    c.label((0, -1), "third scale", pos="center", math=False, size="footnotesize")


def slide(c):
    """A glass slide with a drop of water, a flat piece of skin, and a cover slip on top."""
    c.rounded_rect(-9, -2, 9, 2, 0.6, color="muted", width=1.0, fill=tint(STORE, 0.9))
    c.circle((0, 0.3), 3.2, color=tint("water", 0.3), width=0.8, fill=tint("water", 0.8))     # the water drop
    c.polygon([(-1.6, -0.6), (1.6, -0.4), (1.4, 1.2), (-1.8, 1.0)], color=MEMBRANE, width=0.7,
              fill=tint(MEMBRANE, 0.7))                                                        # the skin
    c.rounded_rect(-4, 3, 4, 3.6, 0.2, color="muted", width=0.8, fill=tint("water", 0.9))      # the cover slip
    c.label((-9, -1), "slide", pos="left", math=False, size="footnotesize")
    c.label((0, 3.6), "cover", pos="above", math=False, size="footnotesize")
    c.label((0, -2.4), "water, skin", pos="below", math=False, size="footnotesize")


def phone(c):
    """A phone with a clip lens over the slide, and a lamp behind white paper below."""
    c.rounded_rect(-5, 7, 5, 13, 0.8, color="ink", width=1.0, fill=tint("muted", 0.4))         # the phone
    c.circle((0, 7.4), 0.9, color="ink", width=0.9, fill=tint("muted", 0.2))                   # the clip lens
    c.rounded_rect(-6, 3.2, 6, 4.4, 0.3, color="muted", width=0.9, fill=tint(STORE, 0.9))       # the slide
    c.rounded_rect(-7, -3, 7, 0.5, 0.3, color="muted", width=0.9, fill="white")                 # white paper
    c.circle((0, -5.5), 1.5, color="ink", width=0.9, fill=tint("energy", 0.6))                  # the lamp
    for a in np.linspace(0, 2 * np.pi, 8, endpoint=False):
        c.path([(1.8 * np.cos(a), -5.5 + 1.8 * np.sin(a)), (2.6 * np.cos(a), -5.5 + 2.6 * np.sin(a))],
               color="energy", width=0.8)
    c.label((5, 10), "phone", pos="right", math=False, size="footnotesize")
    c.label((-0.9, 7.4), "lens", pos="left", math=False, size="footnotesize")
    c.label((-7, -1.3), "paper", pos="left", math=False, size="footnotesize")
    c.label((2.8, -5.5), "lamp", pos="right", math=False, size="footnotesize")


@figure("c1-02-lab-setup", size=(FULL, 3.2), panels=3,
        alt="Left: an onion cut in half from top to root, with the third fleshy scale marked, and a small square "
            "marked half way up on its inner side. Middle: a slide with a drop of water, a flat piece of skin "
            "and a cover. Right: a phone with a clip lens above the slide, and a lamp behind white paper below "
            "it.")
def lab_setup(a, b, c):
    onion(a)
    slide(b)
    phone(c)
    a.caption = "the onion"
    b.caption = "the slide"
    c.caption = "the phone and lamp"
    bio.not_to_scale(a, (0, -11))
