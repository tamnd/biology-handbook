"""C1, Chapter 5, fig:closing-sheet. A flat sheet closes into a bag to be rid of its costly rim of bare tails. A
schematic, not to scale."""

import numpy as np

from bhb.figlib import FULL, figure

from _c1_05 import CODE, TAIL, bilayer, lipid  # noqa: F401

PANELS = 4


def rim_mark(c, at, label=False):
    """The one key thing: a bare rim of tails, marked in the accent."""
    c.circle(at, 0.33, color="accent", width=1.1, dash="dashed")
    if label:
        c.text((at[0], at[1] - 0.55), "bare tails, costly", pos="below", color="accent")


def arc_bilayer(c, centre, r_mid, a0, a1, n, length, width=1.0, closed=False):
    """A curved bilayer along an arc: an outer leaflet with heads out and an inner leaflet with heads in, their
    tails meeting in the shell. With closed=True the ends do not repeat, for a full bag."""
    angs = np.linspace(a0, a1, n, endpoint=not closed)
    for ang in angs:
        r = np.radians(ang)
        d = np.array([np.cos(r), np.sin(r)])
        outer = centre + (r_mid + length) * d
        inner = centre + (r_mid - length) * d
        lipid(c, outer, angle=ang + 180, length=length, width=width, head_r=0.14, tail_len=0.5)
        lipid(c, inner, angle=ang, length=length, width=width, head_r=0.14, tail_len=0.5)


@figure("c1-05-closing-sheet", size=(FULL, 1.9), panels=4,
        alt="Four panels. Loose lipids float in water. They lie in a flat double sheet with a bare rim of tails all "
            "round. The sheet bows into a bowl and the rim is smaller. The sheet closes into a round bag with no edge.")
def closing_sheet(p1, p2, p3, p4):
    rng = np.random.default_rng(6)

    # panel 1: loose lipids, every way
    for _ in range(9):
        at = (rng.uniform(-1.3, 1.3), rng.uniform(-1.3, 1.3))
        lipid(p1, at, angle=rng.uniform(0, 360), length=0.9, width=0.9, head_r=0.16, tail_len=0.5)
    p1.caption = "loose lipids"

    # panel 2: a flat sheet with a bare rim at each cut end
    xs, (yt, yb) = bilayer(p2, -1.2, 1.2, 0.0, 0.5, 0.8, head_r=0.16, tail_len=0.5, width=0.9)
    rim_mark(p2, (-1.4, 0.0), label=True)
    rim_mark(p2, (1.4, 0.0))
    p2.caption = "a flat sheet"

    # panel 3: the sheet bowed into a bowl, the rim smaller
    cen, rmid = np.array([0.0, -0.2]), 1.0
    arc_bilayer(p3, cen, rmid, -50, 230, 10, 0.5, width=0.85)
    for ang in (-50, 230):
        rim_mark(p3, cen + rmid * np.array([np.cos(np.radians(ang)), np.sin(np.radians(ang))]))
    p3.caption = "a bowl"

    # panel 4: a closed bag, no edge
    arc_bilayer(p4, (0, 0), 1.05, 0, 360, 15, 0.45, width=0.85, closed=True)
    p4.caption = "a closed bag"
