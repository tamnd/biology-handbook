"""C1, Chapter 2, fig:cheek-photo. Our own drawing of human cheek cells: flat pale cells, each with one nucleus,
some single and some in a clump. We draw it ourselves: the book cannot yet embed a photograph. Not to scale."""

import numpy as np

from bhb.figlib import HALF, figure, tint
from bhb.figlib import bio

from _c1_02 import CODE, DNA  # noqa: F401

# a cheek cell is about 71 um across, the nucleus about 12 um (choudhary2024). No scale bar: not to scale.
CELL = tint("energy", 0.86)


def cheek(c, centre, r, seed):
    """A flat cheek cell: a wide, pale, uneven blob with one small dark nucleus."""
    rng = np.random.default_rng(seed)
    t = np.linspace(0, 2 * np.pi, 20, endpoint=False)
    rad = r * (1 + 0.07 * rng.normal(0, 1, t.size))
    pts = [centre + np.array([rr * np.cos(a), 0.8 * rr * np.sin(a)]) for a, rr in zip(t, rad)]
    c.spline(pts, color="muted", width=0.7, closed=True, fill=CELL)
    c.circle(centre + rng.uniform(-0.2, 0.2, 2) * r, 0.17 * r, fill=tint(DNA, 0.35), color="ink", width=0.5)


@figure("c1-02-cheek-photo", size=(HALF, 2.4), aspect="equal",
        alt="A drawing of flat, pale cells with uneven edges and one small dark nucleus each. Some lie single and"
            " some in a clump.")
def cheek_photo(c):
    cheek(c, np.array([-16.0, 8.0]), 10, 1)         # single cells
    cheek(c, np.array([15.0, -11.0]), 11, 2)
    for p, s in (((6, 7), 3), ((16, 9), 4), ((10, -2), 5), ((-13, -10), 6)):   # a clump
        cheek(c, np.array(p, float), 9.5, s)
    bio.not_to_scale(c, (0, -24))
