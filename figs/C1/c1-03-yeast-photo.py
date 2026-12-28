"""C1, Chapter 3, fig:yeast-photo. Baker's yeast, our own drawing. Lengths in micrometres.

We did not find a light micrograph of budding yeast whose open licence we could confirm from a named source, so we draw
the cells ourselves, as the brief allows. A yeast cell is about 5 micrometres wide (Section 5 of the chapter), so the
drawing is at true size with a 5 micrometre bar.
"""

import numpy as np

from bhb.figlib import bio, figure

import _c1_03 as k

CODE = "C1"


def cell(c, at, rx, ry, angle, bud, nucleus, seed):
    """One yeast cell, round or oval, with an optional bud and an optional stained spot."""
    out = k.blob(at, rx, ry, seed, wobble=0.05, n=44)
    ca, sa = np.cos(np.radians(angle)), np.sin(np.radians(angle))
    rot = np.array([[ca, -sa], [sa, ca]])
    out = (out - at) @ rot.T + at
    c.path(out, color=k.MEMBRANE, width=0.9, closed=True, fill=k.CYTO)
    if bud is not None:
        bx = at[0] + bud[0]
        by = at[1] + bud[1]
        bud_out = k.blob((bx, by), 0.6 * rx, 0.6 * rx, seed + 1, wobble=0.05, n=36)
        c.path(bud_out, color=k.MEMBRANE, width=0.9, closed=True, fill=k.CYTO)
    if nucleus:
        c.circle(at, 0.26 * min(rx, ry), color="accent", width=0.0, fill="accent")


@figure("c1-03-yeast-photo", size=(3.6, 2.7),
        alt="Round and oval baker's yeast cells, several with a smaller bud attached, and a rust-red spot in many of "
            "them where a stain gathers in the nucleus. Our own drawing, at true size with a 5 micrometre bar.")
def yeast_photo(c):
    cells = [
        ((0, 0), 2.6, 2.4, 10, (2.6, 1.2), True, 1),
        ((7, 1), 2.4, 2.0, -20, None, True, 2),
        ((12.5, -0.5), 2.7, 2.3, 30, (2.3, -1.6), True, 3),
        ((3, -6), 2.3, 2.1, 0, (1.9, -1.9), True, 4),
        ((9, -5.5), 2.2, 2.0, 15, None, False, 5),
        ((14, -6), 2.5, 2.2, -10, (1.9, -2.0), True, 6),
        ((-3, 5), 2.2, 2.0, 40, None, True, 7),
        ((5.5, 6), 2.4, 2.2, -30, (2.2, 1.4), True, 8),
    ]
    for at, rx, ry, angle, bud, nuc, seed in cells:
        cell(c, at, rx, ry, angle, bud, nuc, seed)
    bio.scale_bar(c, (14 - 5, -10.5), 5.0)
