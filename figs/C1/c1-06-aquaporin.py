"""C1, Chapter 6, fig:aquaporin. The water channel aquaporin-1, cut open. Water goes through the narrow neck one molecule at a time; an ion with its coat of water is too wide. Drawn after the known shape (inspired by PDB 1J4N), not traced from it, and not to scale."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from _c1_06 import PROTEIN, SODIUM, WATER, ion, membrane, protein, soft, water


CODE = "C1"


def water_mol(c, p, angle=-90, r=0.26, color=WATER):
    """A water molecule: an oxygen with two hydrogens at about 104 degrees."""
    c.circle(p, r, fill=tint(color, 0.4), color=color)
    for da in (-52, 52):
        a = np.radians(angle + da)
        q = (p[0] + r * 1.4 * np.cos(a), p[1] + r * 1.4 * np.sin(a))
        c.circle(q, r * 0.5, fill=tint(color, 0.2), color=color)


@figure("c1-06-aquaporin", size=(3.97, 3.1),
        alt="A cut through the aquaporin protein across the membrane, drawn as a plum hourglass with a narrow neck. A single file of seven water molecules passes through; the middle one is turned sideways. At the top mouth a sodium ion with its shell of water and a proton are turned away, each marked with a cross.")
def aquaporin(c):
    inches(c, 3.97, 3.1)
    y, x, half = 1.02, 1.62, 0.62
    membrane(c, [(0.56, x - half + 0.02), (x + half - 0.02, x + half + 0.3)], y, h=1.3, r=0.075)
    c.text((0, y + 0.8), "outside", pos="right", gap=0, color="muted")
    c.text((0, y - 0.8), "inside", pos="right", gap=0, color="muted")
    # The protein, carved into an hourglass pore.
    for s in (1, -1):
        c.polygon(soft([(x + s * p, y + q) for p, q in
                        ((half, -0.72), (half, 0.72), (0.34, 0.72), (0.2, 0.3), (0.115, 0.0), (0.2, -0.3), (0.34, -0.72))],
                       0.09), fill=tint(PROTEIN, 0.5), color=PROTEIN)
    # The single file of water; the middle molecule is turned (the key, in the accent).
    ys = np.linspace(0.78, -0.78, 7)
    for i, dy in enumerate(ys):
        water_mol(c, (x - 0.02 * (i == 3), y + dy), angle=0 if i == 3 else -90 + 14 * (-1) ** i, r=0.075,
                  color="accent" if i == 3 else WATER)
    right = x + half + 0.42
    for dy, words, col, target in ((0.52, "water, single file", WATER, (x + 0.09, y + 0.52)),
                                   (0.0, "one water turned", "accent", (x + 0.13, y)),
                                   (-0.42, r"narrow neck,\\about 0.3 nm", "muted", (x + 0.13, y - 0.05))):
        c.segment((right, y + dy), target, color="ink", width=0.5)
        lines(c, (right, y + dy), words, pos="right", align="left", gap=1.5, color=col)
    c.text((x - half, y - 0.86), "aquaporin", pos="below right", gap=0, color=PROTEIN)
    # A sodium ion with its shell, and a proton, are turned away at the mouth.
    na = (x - 0.42, 2.42)
    c.circle(na, 0.15, fill=tint(SODIUM, 0.45), color=SODIUM)
    c.label(na, r"\mathrm{Na^+}", pos="center", color="ink")
    for a in range(0, 360, 45):
        c.circle((na[0] + 0.24 * np.cos(np.radians(a)), na[1] + 0.24 * np.sin(np.radians(a))), 0.055,
                 fill=tint(WATER, 0.3), color=WATER)
    h = (x + 0.42, 2.42)
    c.circle(h, 0.13, fill=tint("energy", 0.6), color="energy")
    c.label(h, r"\mathrm{H^+}", pos="center", color="ink")
    for s, q in ((-1, na), (1, h)):
        c.segment((x + s * 0.3, 2.14), (x + s * 0.17, 1.98), color="accent", width=1.2)
        cross(c, (x + s * 0.15, 1.955), 0.06)
    c.text((x, 2.84), "charge is turned away", pos="center")


def cross(c, p, s=0.22):
    c.segment((p[0] - s, p[1] - s), (p[0] + s, p[1] + s), color="accent", width=1.4)
    c.segment((p[0] - s, p[1] + s), (p[0] + s, p[1] - s), color="accent", width=1.4)
