"""C1, Chapter 2, fig:lab-setup. How to take the picture: the onion, the slide, and the phone with a lamp.
Not to scale."""

import numpy as np

from bhb.figlib import FULL, figure, tint
from bhb.figlib import bio

from _c1_02 import CODE, LIVING, MEMBRANE, STORE  # noqa: F401

def note(c, p, q, words, pos):
    """A word with a thin line to its thing: from p, on the thing, to q, where the word stands on the side pos."""
    c.path([p, q], color="muted", width=0.5)
    c.text(q, words, pos=pos, size="footnotesize", gap=1.5)


def onion(c):
    """An onion cut from top to root, with the third fleshy scale coloured and a small sample square marked."""
    out = [(0, 11), (2.6, 8.8), (6, 5), (7.4, 0), (5, -5), (0, -7.5), (-5, -5), (-7.4, 0), (-6, 5), (-2.6, 8.8)]
    for rx in (-1.2, 0, 1.2):                               # roots at the bottom
        c.path([(rx * 1.2, -7.2), (rx * 1.8, -9.5)], color="muted", width=0.8)
    c.path([(0, 10.5), (0, 12.6)], color="ink", width=1.6)  # the dry neck at the top
    c.spline(out, color="ink", width=1.0, closed=True, fill=tint(MEMBRANE, 0.3))
    for f in (0.9, 0.72, 0.54, 0.36, 0.2):                  # the fleshy scales, nested; the third one is coloured
        col = tint(LIVING, 0.55) if f == 0.54 else "white"
        c.spline([(x * f, y * f - 0.6 * (1 - f)) for x, y in out], color=MEMBRANE, width=0.6, closed=True, fill=col)
    c.polygon([(-3.3, -0.3), (-2.3, -0.3), (-2.3, 1.3), (-3.3, 1.3)], color="accent", width=1.2, fill="white")
    note(c, (-3.2, 1.3), (-5.2, 9.4), "sample", "above")
    note(c, (1.9, 3.4), (5.6, 9.4), "third scale", "above")


def slide(c):
    """The slide from the side: the glass, a drop of water with the flat piece of skin in it, and the cover on top."""
    c.rounded_rect(-9, 0, 9, 1.2, 0.3, color="muted", width=1.0, fill=tint("muted", 0.8))        # the glass slide
    c.spline([(-5.4, 1.2), (-4.9, 2.6), (-3, 3.3), (0, 3.4), (3, 3.3), (4.9, 2.6), (5.4, 1.2)],
             color="water", width=0.8, fill=tint("water", 0.75))                                 # the drop of water
    c.path([(-3.6, 1.9), (3.6, 1.9)], color=MEMBRANE, width=2.4)                                 # the skin
    c.rounded_rect(-5.6, 3.4, 5.6, 4.0, 0.2, color="muted", width=0.8, fill="white")             # the cover
    note(c, (3.5, 3.8), (5.0, 6.6), "cover", "above")
    note(c, (-4.6, 2.5), (-5.4, 6.6), "water", "above")
    note(c, (-2.6, 1.9), (-4.4, -2.6), "onion skin", "below")
    note(c, (6.8, 0.5), (6.0, -2.6), "slide", "below")


def phone(c):
    """A phone with a clip lens over the slide, and a lamp behind white paper below."""
    c.rounded_rect(-6, 10.0, 6, 11.6, 0.6, color="ink", width=1.0, fill=tint("muted", 0.4))      # the phone
    c.rounded_rect(-1.1, 8.6, 1.1, 10.0, 0.2, color="ink", width=0.9, fill=tint("water", 0.6))   # the clip lens
    c.rounded_rect(-6, 5.8, 6, 6.6, 0.3, color="muted", width=0.9, fill=tint("muted", 0.8))      # the slide
    c.path([(-1.6, 7.0), (1.6, 7.0)], color=MEMBRANE, width=1.6)
    c.rounded_rect(-6, 1.6, 6, 2.0, 0.1, color="muted", width=0.9, fill="white")                 # white paper
    c.circle((0, -5.0), 1.5, color="ink", width=0.9, fill=tint("energy", 0.6))                   # the lamp
    for a in np.linspace(0, 2 * np.pi, 8, endpoint=False):
        c.path([(1.9 * np.cos(a), -5.0 + 1.9 * np.sin(a)), (2.7 * np.cos(a), -5.0 + 2.7 * np.sin(a))],
               color="energy", width=0.8)
    c.arrow((0, -1.8), (0, 1.0), color="energy", width=1.0)
    c.arrow((0, 2.5), (0, 5.2), color="energy", width=1.0)
    c.text((0, 12.0), "phone", pos="above", size="footnotesize")
    c.text((1.4, 8.9), "clip lens", pos="right", size="footnotesize")
    c.text((-0.5, 5.5), "slide", pos="below left", size="footnotesize", gap=1)
    c.text((-0.5, 1.3), "white paper", pos="below left", size="footnotesize", gap=1)
    c.text((3.0, -5.0), "lamp", pos="right", size="footnotesize")


@figure("c1-02-lab-setup", size=(5.0, 2.9), panels=3,
        alt="Left: an onion cut in half from top to root, with the third fleshy scale marked, and a small square "
            "marked half way up on its inner side. Middle: a slide with a drop of water, a flat piece of skin "
            "and a cover. Right: a phone with a clip lens above the slide, and a lamp behind white paper below "
            "it.")
def lab_setup(a, b, c):
    for p in (a, b, c):
        p.view(-10, 10, -13, 15.5)
    onion(a)
    slide(b)
    phone(c)
    a.caption = "the onion"
    b.caption = "the slide"
    c.caption = "the phone and lamp"
    bio.not_to_scale(a, (0, -10))
