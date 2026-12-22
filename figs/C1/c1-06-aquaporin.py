"""C1, Chapter 6, fig:aquaporin. The water channel aquaporin-1, cut open. Water goes through the narrow neck one molecule at a time; an ion with its coat of water is too wide. Drawn after the known shape (inspired by PDB 1J4N), not traced from it, and not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_06 import PROTEIN, SODIUM, WATER, bilayer

CODE = "C1"


def water_mol(c, p, angle=-90, r=0.26, color=WATER):
    """A water molecule: an oxygen with two hydrogens at about 104 degrees."""
    c.circle(p, r, fill=tint(color, 0.4), color=color)
    for da in (-52, 52):
        a = np.radians(angle + da)
        q = (p[0] + r * 1.4 * np.cos(a), p[1] + r * 1.4 * np.sin(a))
        c.circle(q, r * 0.5, fill=tint(color, 0.2), color=color)


@figure("c1-06-aquaporin", size=(3.97, 3.3),
        alt="A cut through the aquaporin protein across the membrane, drawn as a plum hourglass with a narrow neck. A single file of seven water molecules passes through; the middle one is turned sideways. At the top mouth a sodium ion with its shell of water and a proton are turned away, each marked with a cross.")
def aquaporin(c):
    bilayer(c, -5.2, 5.2, 0, h=5.0, rh=0.4)
    c.text((-5.4, 2.0), "outside", pos="left", color="muted")
    c.text((-5.4, -2.0), "inside", pos="left", color="muted")
    # The protein, carved into an hourglass pore.
    c.rounded_rect(-2.4, -2.5, 2.4, 2.5, 0.4, fill=tint(PROTEIN, 0.5), color=PROTEIN)
    pore = [(-1.15, 2.5), (-0.75, 1.0), (-0.32, 0.0), (-0.75, -1.0), (-1.15, -2.5),
            (1.15, -2.5), (0.75, -1.0), (0.32, 0.0), (0.75, 1.0), (1.15, 2.5)]
    c.polygon(pore, fill="white", color=PROTEIN, width=0.8)
    c.label((2.4, -1.6), r"\text{aquaporin}", pos="right", color=PROTEIN, math=False)
    # The single file of water; the middle molecule is turned sideways (the key, in the accent).
    ys = np.linspace(2.2, -2.2, 7)
    for i, y in enumerate(ys):
        if i == 3:
            water_mol(c, (0, y), angle=0, color="accent")
        else:
            water_mol(c, (0, y), angle=-90)
    c.label((0.4, 2.2), r"\text{water, single file}", pos="right", color=WATER, math=False)
    c.label((0.45, 0.0), r"\text{one water turned}", pos="right", color="accent", math=False)
    c.text((-2.6, 0.0), "narrow neck,", pos="left", color="muted")
    c.text((-2.6, -0.55), "about 0.3 nm", pos="left", color="muted")
    # A sodium ion with its shell and a proton are turned away at the mouth.
    c.circle((-3.4, 3.4), 0.42, fill=tint(SODIUM, 0.45), color=SODIUM)
    c.label((-3.4, 3.4), r"\mathrm{Na^+}", pos="center", color=SODIUM)
    for a in range(0, 360, 90):
        c.circle((-3.4 + 0.85 * np.cos(np.radians(a)), 3.4 + 0.85 * np.sin(np.radians(a))),
                 0.2, fill=tint(WATER, 0.3), color=WATER)
    cross(c, (-2.3, 3.0))
    c.circle((2.9, 3.4), 0.3, fill=tint("energy", 0.3), color="energy")
    c.label((2.9, 3.4), r"\mathrm{H^+}", pos="center", color="energy")
    cross(c, (2.0, 3.0))
    c.text((0, 4.2), "charge is turned away", pos="above")


def cross(c, p, s=0.22):
    c.segment((p[0] - s, p[1] - s), (p[0] + s, p[1] + s), color="accent", width=1.4)
    c.segment((p[0] - s, p[1] + s), (p[0] + s, p[1] - s), color="accent", width=1.4)
