"""L1, Chapter 16, fig:l1-16-carbon-atom. One path of one carbon atom in five panels. Not to one scale."""

from _l1_16 import (CODE, DUNG, GREEN, SOIL, at, beetle, bend, blade, buffalo, flow, grass, grub, oval, pat, slab, w, words)  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 5
BURROW = tint("ink", 0.72)


def dot(c, x, y, ghost=False):
    """The atom. A ring is a place where it was before."""
    c.point((x, y), color="accent", r=2.6 if not ghost else 2.2, hollow=ghost)


def panel(c, x0, x1, y0, y1, title, ground=None):
    if ground is not None:
        slab(c, x0, x1, y0, ground, SOIL, edge=None)
        c.segment((x0, ground), (x1, ground), color="ink", width=0.8)
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="muted", width=0.8, closed=True)
    words(c, x0, y1 + 0.24, title, pos="right", gap=0)


@figure("l1-16-carbon-atom", size=(w(1), 3.55), aspect="equal",
        alt="Five panels, each with the same red dot for the atom. 1: the dot moves from the air to a blade of grass. 2: a buffalo"
            " eats the grass, and the dot is in its belly. 3: the dot lies in a pat of dung. 4: a black beetle packs dung with"
            " the dot into a tunnel. 5: a pale grub sits in a ball of dung, and an arrow leads the dot out of the soil into the"
            " air.")
def carbon_atom(c):
    c.view(0, 10.58, 0, 7.1)
    top, low = (3.95, 6.6), (0.05, 3.05)
    # 1: a blade of grass
    panel(c, 0.05, 3.35, *top, "1. Into the grass", ground=4.3)
    for r, q, h in (((0.55, 5.7), (1.2, 5.3), 0.10), ((2.75, 5.75), (1.75, 5.7), 0.13), ((1.25, 6.15), (1.45, 5.4), 0.09)):
        blade(c, (1.6, 4.3), q, r, h)
    flow(c, (3.0, 6.35), (2.6, 6.35), (2.3, 5.83))
    dot(c, 3.1, 6.35, ghost=True)
    dot(c, 2.18, 5.62)
    # 2: the buffalo
    panel(c, 3.65, 6.95, *top, "2. Into the buffalo", ground=4.3)
    for x in (4.0, 4.6, 5.3, 5.95, 6.3, 6.68):
        grass(c, x, 4.3, 0.28 if x < 6 else 0.5)
    buffalo(c, 5.18, 4.3, 1.32, grazing=True, width=0.7)
    dot(c, 5.10, 5.08)
    # 3: the pat
    panel(c, 7.25, 10.53, *top, "3. Into the dung", ground=4.3)
    for x in (7.55, 7.85, 9.97, 10.25):
        grass(c, x, 4.3, 0.55)
    pat(c, 8.9, 4.3, 0.85)
    dot(c, 9.15, 4.5)
    # 4: the beetle and its tunnel
    panel(c, 0.05, 5.15, *low, "4. Into the ground", ground=2.25)
    c.spline([(2.65, 2.27), (2.72, 1.75), (3.10, 1.15), (3.45, 0.72), (3.85, 0.42), (4.35, 0.42), (4.55, 0.72), (4.30, 1.02), (3.95, 1.05), (3.62, 1.45),
              (3.32, 1.90), (3.28, 2.27)], color="ink", width=0.8, closed=True, fill=BURROW)
    c.segment((2.70, 2.25), (3.23, 2.25), color=BURROW, width=1.6)
    pat(c, 1.55, 2.25, 1.0)
    for x in (0.33, 4.0, 4.4, 4.85):
        grass(c, x, 2.25, 0.5)
    c.spline(oval(4.12, 0.70, 0.36, 0.23, 15), color="ink", width=0.7, closed=True, fill=DUNG)
    beetle(c, 3.36, 1.42, 0.92, turn=-56, width=0.6)
    flow(c, (1.95, 1.95), (2.3, 1.2), (3.0, 0.78))
    dot(c, 4.15, 0.72)
    # 5: the grub in its ball
    panel(c, 5.45, 10.53, *low, "5. Back to the air", ground=2.25)
    for x in (5.75, 6.1, 9.6, 9.95, 10.25):
        grass(c, x, 2.25, 0.5)
    c.spline(oval(7.6, 1.12, 1.12, 0.90, 5), color="ink", width=0.8, closed=True, fill=DUNG)
    c.spline(oval(7.6, 1.12, 0.80, 0.72, 0), color="ink", width=0.6, closed=True, fill=BURROW)
    grub(c, 7.6, 1.12, 0.58)
    dot(c, 8.02, 1.02)
    flow(c, (8.20, 1.05), (9.25, 1.0), (9.10, 2.72))
    dot(c, 9.10, 2.86, ghost=True)
