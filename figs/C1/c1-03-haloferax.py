"""C1, Chapter 3, fig:haloferax. Haloferax volcanii, an archaeon of salt water. Not to scale with the eukaryotes."""

import numpy as np

from _c1_kit import Part, inches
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


@figure("c1-03-haloferax", size=(2.9, 2.25),
        alt="A flat, irregular cell with a wall of its own kind, blue DNA in several pieces lying free, and orange "
            "grains of ribosomes. Salt crystals are drawn around it.")
def haloferax(c):
    inches(c, 2.9, 2.25)
    p = Part(c, (1.36, 1.14), 0.42)                 # inches for one micrometre
    for at in [(-2.95, 0.9), (2.75, 0.75), (-2.8, -1.7), (2.55, -1.3), (1.3, 1.55)]:
        crystal(p, at, 0.4)
    outline = k.blob((0, 0), 2.3, 1.3, seed=9, wobble=0.22, n=64)
    p.path(outline, color=k.WALL, width=1.4, closed=True, fill=k.CYTO)
    inner = k.blob((0, 0), 2.1, 1.15, seed=9, wobble=0.22, n=64)
    p.path(inner, color=k.MEMBRANE, width=0.7, closed=True)
    for cx, cy, r in [(-0.9, 0.2, 0.5), (0.3, 0.4, 0.45), (0.9, -0.3, 0.4), (-0.2, -0.4, 0.35)]:
        p.path(k.loop((cx, cy), r, 0.7 * r, seed=int(10 * cx + cy) + 20), color=k.DNA, width=0.9, closed=True)
    pts = k.scatter(inner * 0.8, 21, 14, 0.42)
    k.grains(p, pts, 0.09)
    grain = max(pts, key=lambda q: q[0] - q[1])
    for at, to, words, pos in (((2.52, 0.98), grain, "ribosomes", "right"), ((0.75, 0.36), (-0.24, -0.6), "DNA", "below"),
                               ((0.95, 1.9), outline[np.argmin(np.hypot(*(outline - (-0.7, 1.1)).T))], "wall", "above")):
        c.segment(at, np.array([1.36, 1.14]) + 0.42 * np.array(to), color="muted", width=0.5)
        c.text(at, words, pos=pos, gap=1.5)
    c.text((2.72, 1.64), "salt", pos="above", gap=2)
    bio.scale_bar(c, (1.5, 0.24), 0.42, text="1 µm")
