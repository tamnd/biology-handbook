"""F2, Chapter 6, fig:solvation-strip. Five panels that follow mech:f2-06-dissolve: a dry salt crystal, water facing
its charges, water loosening one ion, a freed ion in its shell, and the ions spread through the liquid."""

import math

from _f2_06 import CODE, WATER, ion_ball, water_molecule, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 5         # the strip has five panels, one per step of mech:f2-06-dissolve
NA = "accent"      # sodium ion, small and positive
CL = "protein"     # chloride ion, larger and negative
RNA, RCL = 0.12, 0.18
CY = 1.45          # the middle height of a panel
G = 0.34           # the lattice spacing


def na(c, p):
    ion_ball(c, p, RNA, "+", color=NA)


def cl(c, p):
    ion_ball(c, p, RCL, "-", color=CL)


def lattice(c, cx, drop=None):
    """A three by three block of alternating ions, centred on (cx, CY). drop names a grid cell (i, j) to leave out."""
    for i in range(3):
        for j in range(3):
            if drop is not None and (i, j) == drop:
                continue
            p = (cx + (j - 1) * G, CY + (i - 1) * G)
            (na if (i + j) % 2 == 0 else cl)(c, p)


def wat(c, cx, cy, toward):
    """A water molecule at (cx, cy) with its oxygen turned toward the point `toward`."""
    ang = math.degrees(math.atan2(toward[1] - cy, toward[0] - cx))
    water_molecule(c, (cx, cy), r=0.1, angle=ang, color=WATER)


@figure("f2-06-solvation-strip", size=(w(1), 2.4), aspect="auto",
        alt="A strip of five panels, left to right, numbered one to five. Panel one: a square block of salt, a lattice"
            " of small positive sodium ions and larger negative chloride ions, dry. Panel two: water molecules crowd"
            " up to one corner of the block, each turned so its oxygen faces a positive ion or its hydrogen atoms face"
            " a negative ion. Panel three: several water molecules pull together on one surface ion, loosening it from"
            " the lattice. Panel four: a single freed ion drifts into the water, wrapped in a close ring of water"
            " molecules all turned toward it, its shell of water. Panel five: the block is gone and many separate ions,"
            " each in its own water shell, are spread through the liquid.")
def solvation_strip(c):
    cxs = [1.1 + i * 2.0 for i in range(5)]
    captions = ["dry crystal", "water faces the charges", "one ion loosened", "freed ion in its shell", "all spread"]
    for k, cx in enumerate(cxs):
        c.label((cx, 2.3), str(k + 1), pos="center", size="footnotesize", color="mutedtext")
        c.text((cx, 0.35), captions[k], pos="below", size="footnotesize", color="mutedtext")

    # panel 1: the dry crystal
    lattice(c, cxs[0])

    # panel 2: water crowds the top-right corner and turns to face the charges
    cx = cxs[1]
    lattice(c, cx)
    corner_na = (cx + G, CY + G)          # the top-right ion, a sodium
    for dx, dy in [(0.4, 0.42), (0.52, 0.1), (0.18, 0.5)]:
        wat(c, corner_na[0] + dx, corner_na[1] + dy, corner_na)

    # panel 3: several waters pull one surface ion loose
    cx = cxs[2]
    lattice(c, cx, drop=(2, 2))
    freed = (cx + G + 0.4, CY + G + 0.35)
    na(c, freed)
    for ang in (120, 170, 60, 210):
        p = (freed[0] + 0.32 * math.cos(math.radians(ang)), freed[1] + 0.32 * math.sin(math.radians(ang)))
        wat(c, p[0], p[1], freed)
        c.arrow((p[0], p[1]), (freed[0] + 0.18 * math.cos(math.radians(ang)),
                freed[1] + 0.18 * math.sin(math.radians(ang))), color="muted", width=0.6)

    # panel 4: one freed ion in a full shell of water
    cx = cxs[3]
    centre = (cx, CY)
    na(c, centre)
    R = 0.42
    for k in range(6):
        ang = 60 * k + 20
        p = (centre[0] + R * math.cos(math.radians(ang)), centre[1] + R * math.sin(math.radians(ang)))
        wat(c, p[0], p[1], centre)
    c.circle(centre, R + 0.16, color=WATER, width=0.5, dash="dotted")

    # panel 5: the ions spread, each in its own shell
    cx = cxs[4]
    spread = [(cx - 0.45, CY + 0.45, na), (cx + 0.5, CY + 0.3, cl),
              (cx - 0.2, CY - 0.45, cl), (cx + 0.4, CY - 0.4, na)]
    for x, y, draw in spread:
        draw(c, (x, y))
        c.circle((x, y), 0.26, color=WATER, width=0.4, dash="dotted")
        for k in range(4):
            ang = 90 * k + 45
            p = (x + 0.26 * math.cos(math.radians(ang)), y + 0.26 * math.sin(math.radians(ang)))
            wat(c, p[0], p[1], (x, y))
