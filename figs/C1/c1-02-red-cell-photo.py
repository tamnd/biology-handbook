"""C1, Chapter 2, fig:red-cell-photo. Our own drawing in the style of an electron micrograph of human red cells.
We draw it ourselves: the book cannot yet embed a photograph. Not to scale."""

import numpy as np

from bhb.figlib import HALF, figure, tint
from bhb.figlib import bio

from _c1_02 import CODE  # noqa: F401

GREY = tint("muted", 0.4)
DARK = tint("muted", 0.15)


def disc(c, centre, r, angle):
    """A biconcave red cell seen from near above: a round rim with a dark dent in the middle."""
    a = np.radians(angle)
    u, v = np.array([np.cos(a), np.sin(a)]), np.array([-np.sin(a), np.cos(a)])
    rim = [centre + r * np.cos(t) * u + 0.86 * r * np.sin(t) * v for t in np.linspace(0, 2 * np.pi, 48)]
    c.spline(rim, color="ink", width=0.7, closed=True, fill=GREY)
    dent = [centre + 0.5 * r * np.cos(t) * u + 0.42 * r * np.sin(t) * v for t in np.linspace(0, 2 * np.pi, 36)]
    c.spline(dent, color=None, closed=True, fill=DARK)


def on_edge(c, centre, r):
    """A red cell resting on its edge: a dumb-bell with a waist in the middle."""
    t = np.linspace(0, 2 * np.pi, 48)
    pts = [centre + (0.34 * r * (1 - 0.6 * np.cos(2 * s))) * np.array([np.cos(s), 0])
           + r * np.array([0, np.sin(s)]) for s in t]
    c.spline(pts, color="ink", width=0.7, closed=True, fill=GREY)


@figure("c1-02-red-cell-photo", size=(HALF, 2.4), aspect="equal",
        alt="A drawing in the style of an electron micrograph of human red blood cells: discs with a dent in the"
            " middle, some lying flat and some on edge.")
def red_cell_photo(c):
    disc(c, (0, 0), 7, 10)
    disc(c, (12, 6), 7, -20)
    disc(c, (-11, 7), 6.5, 35)
    disc(c, (-9, -9), 7, -10)
    disc(c, (9, -8), 6.5, 15)
    on_edge(c, (2, 13), 6.5)
    bio.not_to_scale(c, (0, -17))
