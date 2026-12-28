"""L5, Chapter 9, fig:l5-09-gall-cut (04-written-on-a-leaf.md). Three galls of the goldenrod fly, about as large as life."""

import numpy as np

from _l5_09 import closed, oval, put, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = 1.7, 1.95
X, Y, R = 0.85, 0.98, 0.60
WOOD, STEM = tint("membrane", 0.62), tint("membrane", 0.45)
FLESH = tint("membrane", 0.88)


def stem(c):
    c.polygon([(X - 0.085, 0.0), (X + 0.085, 0.0), (X + 0.075, H), (X - 0.075, H)], fill=STEM, color="ink", width=0.8)


def ball(c):
    c.polygon(closed((X, Y + R), (X + 0.42, Y + 0.45), (X + R, Y), (X + 0.42, Y - 0.45), (X, Y - R), (X - 0.42, Y - 0.45), (X - R, Y), (X - 0.42, Y + 0.45)), fill=WOOD, color="ink",
              width=1.0)


def skin(c):
    """Fine lines of the dry skin, from pole to pole."""
    for m in (-0.42, -0.22, 0.02, 0.24, 0.44):
        c.path(np.stack([X + m * np.cos(np.linspace(-1.05, 1.05, 14)) * 1.02, Y + 0.53 * np.sin(np.linspace(-1.05, 1.05, 14)) / np.sin(1.05) * 0.98], axis=1), color=tint("membrane", 0.25),
               width=0.5)


@figure("l5-09-gall-cut", size=(w(1), 2.35), panels=3,
        alt="Three round galls on stems. Panel a: cut in half, with a larva in the middle and a narrow tunnel that ends below the skin. Panel b: one small clean round "
            "hole. Panel c: a wide ragged hole that reaches to the middle.")
def gall_cut(a, b, d):
    for c in (a, b, d):
        c.view(0, W, 0, H)
        stem(c)
        ball(c)
    a.polygon(oval(X, Y, R - 0.05), fill=FLESH, color=tint("membrane", 0.25), width=0.7)
    a.polygon(sh.tube(np.array([(X + 0.08, Y + 0.04), (X + 0.27, Y + 0.165), (X + 0.42, Y + 0.262)]), 0.085), fill="white", color="ink", width=0.7)
    a.polygon(oval(X, Y, 0.165, 0.145), fill="white", color="ink", width=0.8)
    a.polygon(put(X - 0.005, Y - 0.005, 1, 25)(oval(0, 0, 0.115, 0.075)), fill=tint("rna", 0.70), color="ink", width=0.8)
    for u in (-0.05, 0.0, 0.05):
        a.path(put(X - 0.005, Y - 0.005, 1, 25)([(u, -0.066), (u + 0.012, 0), (u, 0.066)]), color="ink", width=0.4)
    a.caption = "the larva waits"
    skin(b)
    b.polygon(oval(X + 0.24, Y + 0.17, 0.062), fill=tint("ink", 0.08), color="ink", width=0.8)
    b.caption = "the fly has left"
    skin(d)
    d.polygon([(X - 0.30, Y + 0.10), (X - 0.20, Y + 0.27), (X - 0.07, Y + 0.24), (X + 0.04, Y + 0.34), (X + 0.16, Y + 0.22), (X + 0.30, Y + 0.20), (X + 0.25, Y + 0.05), (X + 0.33, Y - 0.10),
               (X + 0.17, Y - 0.16), (X + 0.08, Y - 0.28), (X - 0.08, Y - 0.19), (X - 0.24, Y - 0.20), (X - 0.22, Y - 0.04)], fill=FLESH, color="ink", width=0.9)
    d.polygon([(X - 0.17, Y + 0.06), (X - 0.08, Y + 0.16), (X + 0.06, Y + 0.18), (X + 0.17, Y + 0.08), (X + 0.14, Y - 0.07), (X + 0.02, Y - 0.14), (X - 0.13, Y - 0.09)], fill=tint("ink", 0.12),
              color=None)
    d.caption = "a bird was here"
