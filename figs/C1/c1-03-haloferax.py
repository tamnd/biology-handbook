"""C1, Chapter 3, fig:haloferax. Haloferax volcanii, an archaeon of salt water. Not to scale with the eukaryotes."""

import numpy as np

from bhb.figlib import HALF, bio, figure

import _c1_03 as k

CODE = "C1"


def crystal(c, at, s):
    """A small salt crystal, drawn as a cube."""
    x, y = at
    c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], color="muted", width=0.6, fill="#EEF1F4")
    c.segment((x, y + s), (x + 0.3 * s, y + 1.3 * s), color="muted", width=0.5)
    c.segment((x + s, y + s), (x + 1.3 * s, y + 1.3 * s), color="muted", width=0.5)
    c.segment((x + 0.3 * s, y + 1.3 * s), (x + 1.3 * s, y + 1.3 * s), color="muted", width=0.5)


@figure("c1-03-haloferax", size=(HALF, 2.0),
        alt="A flat, irregular cell with a wall of its own kind, blue DNA in several pieces lying free, and orange "
            "grains of ribosomes. Salt crystals are drawn around it.")
def haloferax(c):
    rng = np.random.default_rng(3)
    for at in [(-3.3, 1.2), (2.9, 0.9), (-2.6, -1.6), (2.4, -1.5), (0.2, 1.9)]:
        crystal(c, at, 0.4)
    outline = k.blob((0, 0), 2.3, 1.3, seed=9, wobble=0.22, n=64)
    c.path(outline, color=k.WALL, width=1.4, closed=True, fill=k.CYTO)
    inner = k.blob((0, 0), 2.1, 1.15, seed=9, wobble=0.22, n=64)
    c.path(inner, color=k.MEMBRANE, width=0.7, closed=True)
    for cx, cy, r in [(-0.9, 0.2, 0.5), (0.3, 0.4, 0.45), (0.9, -0.3, 0.4), (-0.2, -0.4, 0.35)]:
        c.path(k.loop((cx, cy), r, 0.7 * r, seed=int(10 * cx + cy) + 20), color=k.DNA, width=0.9, closed=True)
    pts = k.scatter(inner * 0.8, 21, 14, 0.42)
    k.grains(c, pts, 0.11)
    c.text((0.3, 0.4), "DNA", pos="above")
    c.text((2.6, 1.6), "salt", pos="right")
    c.text((2.3, -0.4), "ribosomes", pos="right")
    c.segment((2.2, -0.35), (pts[0][0], pts[0][1]), color="muted", width=0.4)
    c.text((-2.4, -1.0), "wall", pos="left")
    bio.scale_bar(c, (2.3 - 1.0, -2.0), 1.0)
