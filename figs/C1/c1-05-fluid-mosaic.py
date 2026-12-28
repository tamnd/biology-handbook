"""C1, Chapter 5, fig:fluid-mosaic. The fluid mosaic model (singer1972): proteins of several shapes set in a fluid
lipid bilayer, with sugar chains on the outer face and lipids and proteins drifting sideways.

A schematic drawing, not to scale. The sheet is drawn in a shallow three dimensions: a cut front edge shows the
bilayer, and the top face recedes behind it. The rust accent marks only the sideways drift, the one new idea of this
figure (the mosaic is fluid)."""

import numpy as np

from bhb.figlib import FULL, figure, tint

from _c1_05 import (CODE, HEAD, PROTEIN, SUGAR, TAIL, crooked_arrow, lipid,  # noqa: F401
                    protein_blob)

ACCENT = "accent"


def ymid_at(x, xl, xr, base=2.5, amp=0.28):
    return base + amp * np.sin(np.pi * (x - xl) / (xr - xl))


def sugar(c, at, up=0.6):
    """A small branching sugar chain on the outer face, in the carbohydrate colour."""
    x, y = at
    c.segment((x, y), (x, y + up), color=SUGAR, width=1.0)
    for dx in (-0.22, 0.22):
        c.segment((x, y + up * 0.6), (x + dx, y + up * 0.95), color=SUGAR, width=1.0)
        c.circle((x + dx, y + up * 0.95), 0.07, color=SUGAR, width=0.8, fill=SUGAR)
    c.circle((x, y + up), 0.07, color=SUGAR, width=0.8, fill=SUGAR)


@figure("c1-05-fluid-mosaic", size=(FULL, 2.2),
        alt="A broad sweep of bilayer drawn in three dimensions, slightly curved. Many lipids make the double sheet. "
            "Proteins of different shapes are set into it: some crossing the whole sheet, some on the surface, some "
            "tied by a tail. A few proteins carry branching sugar chains on the outer face. Thin crooked arrows show "
            "lipids and proteins drifting sideways within the sheet.")
def fluid_mosaic(c):
    xl, xr = 1.0, 12.0
    length = 0.82
    back = np.array([0.9, 0.78])          # the offset of the receding top face

    # the top face recedes behind the front edge: a light band, drawn first so the front sits over it
    xs_face = np.linspace(xl, xr, 40)
    front_top = [np.array([x, ymid_at(x, xl, xr) + length]) for x in xs_face]
    face = front_top + [p + back for p in reversed(front_top)]
    c.region(face, color=HEAD, k=0.85)
    rng = np.random.default_rng(5)
    keep = [(2.65, 0.75, 0.3), (6.3, 0.7, 0.85), (10.4, 0.5, 0.95), (11.4, 0.7, 0.35), (4.0, 0.5, 0.95), (8.2, 0.5, 0.95)]
    for k in range(60):                   # heads of the lipids on the top face, clear of the proteins and arrows
        x = xl + (0.02 + 0.96 * k / 59) * (xr - xl)
        p = np.array([x, ymid_at(x, xl, xr) + length]) + back * (0.3, 0.55, 0.8)[k % 3] + rng.uniform(-0.04, 0.04, 2)
        if any(abs(p[0] - at) < w for at, w, _ in keep):
            continue
        c.circle(p, 0.08, color=HEAD, width=0.6, fill=tint(HEAD, 0.4))

    # the cut front edge: two rows of lipids, heads out and tails to the dry middle
    xs = np.arange(xl, xr + 0.01, 0.82)
    for x in xs:
        if min(abs(x - 4.0), abs(x - 8.2)) < 0.6:      # the two proteins that cross the sheet stand here
            continue
        ym = ymid_at(x, xl, xr)
        lipid(c, (x, ym + length), angle=-90, length=length, head_r=0.14, tail_len=0.5, width=0.9)
        lipid(c, (x, ym - length), angle=+90, length=length, head_r=0.14, tail_len=0.5, width=0.9)

    # proteins of several shapes set in the sheet
    ym4 = ymid_at(4.0, xl, xr)
    protein_blob(c, (4.0, ym4), 0.7, 2 * length + 0.5)           # transmembrane, crosses the whole sheet
    sugar(c, (4.0, ym4 + length + 0.35))
    ym8 = ymid_at(8.2, xl, xr)
    protein_blob(c, (8.2, ym8), 0.6, 2 * length + 0.5)           # a second transmembrane
    sugar(c, (8.2, ym8 + length + 0.35))
    ym6 = ymid_at(6.3, xl, xr)
    protein_blob(c, (6.3, ym6 + length + 0.3), 0.7, 0.5)         # peripheral, rests on the top face
    # lipid-anchored: a blob held above the face by a single tail that dips into the top leaflet
    ym10 = ymid_at(10.4, xl, xr)
    protein_blob(c, (10.4, ym10 + length + 0.7), 0.6, 0.45)
    tail_pts = [(10.4 + 0.08 * np.sin(3 * np.pi * t), ym10 + length + 0.45 - 0.45 * t) for t in np.linspace(0, 1, 16)]
    c.spline(tail_pts, color=TAIL, width=0.9)

    # the accent: sideways drift of two lipids and one protein, the one new idea here
    crooked_arrow(c, (2.1, ym4 + length + 0.35), (3.2, ym4 + length + 0.45), color=ACCENT, width=1.1)
    crooked_arrow(c, (10.85, ym10 + length + 0.7), (11.9, ym10 + length + 0.6), color=ACCENT, width=1.1)
    crooked_arrow(c, (5.75, ym6 + length + 0.85), (6.9, ym6 + length + 0.85), color=ACCENT, width=1.1)
    c.label((6.3, ym6 + length + 1.05), "sideways drift", pos="above", color=ACCENT, math=False)
