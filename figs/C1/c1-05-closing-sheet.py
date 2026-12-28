"""C1, Chapter 5, fig:closing-sheet. A flat sheet closes into a bag to be rid of its costly rim of bare tails. A
schematic, not to scale."""

import numpy as np

from bhb.figlib import FULL, figure

from _c1_05 import CODE, TAIL, bilayer, lipid  # noqa: F401


def rim_mark(c, at):
    """The one key thing: a bare rim of tails, marked in the accent."""
    c.circle(at, 0.33, color="accent", width=1.1, dash="dashed")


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

PANELS = 4          # one step of the picture for each step of the mechanism


@figure("c1-05-closing-sheet", size=(FULL, 2.0), panels=4,
        alt="Four panels. Loose lipids float in water. They lie in a flat double sheet with a bare rim of tails all "
            "round. The sheet bows into a bowl and the rim is smaller. The sheet closes into a round bag with no edge.")
def closing_sheet(p1, p2, p3, p4):
    for p in (p1, p2, p3, p4):
        p.view(-2.0, 2.0, -2.25, 1.75)
    # panel 1: loose lipids, every way, none on another
    for x, y, ang in ((-1.35, 1.2, -60), (0.1, 1.45, -150), (1.3, 1.15, 200), (-0.6, 0.35, -110), (0.75, 0.2, -20),
                      (-1.55, -0.35, 10), (0.1, -0.5, -100), (1.5, -0.75, 150), (-0.9, -1.55, 40), (0.8, -1.6, 20)):
        lipid(p1, (x, y), angle=ang, length=0.9, width=0.9, head_r=0.16, tail_len=0.5)
    p1.caption = "loose lipids"
    # panel 2: a flat sheet with a bare rim at each cut end
    bilayer(p2, -1.2, 1.2, 0.0, 0.5, 0.8, head_r=0.16, tail_len=0.5, width=0.9)
    rim_mark(p2, (-1.45, 0.0))
    rim_mark(p2, (1.45, 0.0))
    p2.segment((-1.45, -0.33), (-1.45, -1.3), color="accent", width=0.6)
    p2.segment((1.45, -0.33), (1.45, -1.3), color="accent", width=0.6)
    p2.text((0, -1.3), "bare tails, costly", pos="below", color="accent", gap=1.5)
    p2.caption = "a flat sheet"
    # panel 3: the sheet bowed into a bowl, the rim smaller
    cen, rmid = np.array([0.0, 0.0]), 1.0
    arc_bilayer(p3, cen, rmid, -50, 230, 10, 0.5, width=0.85)
    for ang in (-50, 230):
        rim_mark(p3, cen + rmid * np.array([np.cos(np.radians(ang)), np.sin(np.radians(ang))]))
    p3.caption = "a bowl"
    # panel 4: a closed bag, no edge
    arc_bilayer(p4, (0, 0), 1.05, 0, 360, 15, 0.45, width=0.85, closed=True)
    p4.caption = "a closed bag"
