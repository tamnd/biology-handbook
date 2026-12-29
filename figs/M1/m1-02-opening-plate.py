"""M1, Chapter 2, fig:m1-02-opening-plate. The twenty side chains, hung from a bar that stands for the chain."""

import math

import numpy as np
from _m1_02 import CODE, TONE, Mol, card, fan, inch, say  # noqa: F401
from bhb.figlib import figure, tint

B = 0.17
A = "C0 0,0; "


def ring(names, words, first, toward, n):
    pts = fan(first, toward, n)
    return pts, "; ".join(
        f"{k}{':' + w if w else ''} {p[0]:.4f},{p[1]:.4f}" for k, w, p in zip(names, words, pts, strict=True)
    )


def arm(*angles):
    p = np.zeros(2)
    for a in angles:
        p = p + (math.cos(math.radians(a)), math.sin(math.radians(a)))
    return p


STEM = arm(-120, -60)
_, HEX = ring(["CG", "CD1", "CE1", "CZ", "CE2", "CD2"], [""] * 6, STEM, -60, 6)
HEXR = "CB-CG CG=CD1 CD1-CE1 CE1=CZ CZ-CE2 CE2=CD2 CD2-CG"
P5, FIVE = ring(["CG", "CD2", "CE2", "NE1", "CD1"], ["", "", "", "NH", ""], STEM, -78, 5)
out = (P5[1] + P5[2]) / 2 - np.mean(P5, axis=0)
out = out / np.linalg.norm(out)
MID = (P5[1] + P5[2]) / 2 + out * math.sqrt(3) / 2
# the ring of six goes CD2, CE2, CZ2, CH2, CZ3, CE3
SIX = "; ".join(
    f"{k} {p[0]:.4f},{p[1]:.4f}"
    for k, p in {
        "CZ2": MID + (P5[2] - P5[1]),
        "CH2": 2 * MID - P5[1],
        "CZ3": 2 * MID - P5[2],
        "CE3": MID - (P5[2] - P5[1]),
    }.items()
)
_, IMI = ring(["CG", "ND1", "CE1", "NE2", "CD2"], ["", "N", "", "NH", ""], STEM, -72, 5)
q = fan((0.5, 0), -90 - 36, 5)

SIDE = {
    "A": "CB C0 -90",
    "V": "CB C0 -90; CG1 CB -150; CG2 CB -30",
    "L": "CB C0 -120; CG CB -60; CD1 CG -120; CD2 CG 0",
    "I": "CB C0 -90; CG2 CB -150; CG1 CB -30; CD1 CG1 -90",
    "M": "CB C0 -60; CG CB -120; SD CG -60; CE SD -120",
    "F": "CB C0 -120; " + HEX,
    "W": "CB C0 -120; " + FIVE + "; " + SIX,
    "G": "HA:H C0 -90",
    "S": "CB C0 -120; OG:OH CB -60",
    "T": "CB C0 -90; OG1:HO CB -150; CG2 CB -30",
    "C": "CB C0 -120; SG:SH CB -60",
    "N": "CB C0 -120; CG CB -60; OD1:O CG 0 =; ND2:NH2 CG -120",
    "Q": "CB C0 -60; CG CB -120; CD CG -60; OE1:O CD 0 =; NE2:NH2 CD -120",
    "Y": "CB C0 -120; " + HEX + "; OH:OH CZ -60",
    "D": "CB C0 -120; CG CB -60; OD1:O CG 0 =; OD2:O- CG -120",
    "E": "CB C0 -60; CG CB -120; CD CG -60; OE1:O CD 0 =; OE2:O- CD -120",
    "K": "CB C0 -60; CG CB -120; CD CG -60; CE CD -120; NZ:NH3+ CE -60",
    "R": "CB C0 -60; CG CB -120; CD CG -60; NE:HN CD -120; CZ NE -60; NH1:NH2+ CZ 0 =; NH2:NH2 CZ -120",
    "H": "CB C0 -120; " + IMI,
}
RINGS = {
    "F": HEXR,
    "Y": HEXR,
    "W": "CB-CG CG-CD2 CD2=CE2 CE2-NE1 NE1-CD1 CD1=CG CE2-CZ2 CZ2=CH2 CH2-CZ3 CZ3=CE3 CE3-CD2",
    "H": "CB-CG CG-ND1 ND1=CE1 CE1-NE2 NE2-CD2 CD2=CG",
}
THREE = dict(
    zip(
        "AVLIMFWPGSTCNQYDEKRH",
        "Ala Val Leu Ile Met Phe Trp Pro Gly Ser Thr Cys Asn Gln Tyr Asp Glu Lys Arg His".split(),
        strict=True,
    )
)
ROWS = [  # name, letters with the place of each, colour, height of the row
    ("Oily", "AVLIMFWP", [0.75, 1.23, 1.76, 2.3, 2.84, 3.34, 4.17, 4.93], ["oily"] * 8, 1.07),
    ("Polar", "GSTCNQY", [0.75, 1.3, 1.95, 2.55, 3.18, 3.92, 4.68], ["polar"] * 7, 1.09),
    ("Charged", "DEKRH", [0.9, 1.75, 2.7, 3.65, 4.72], ["minus", "minus", "plus", "plus", "plus"], 1.33),
]


@figure("m1-02-opening-plate",
    size=(5.33, 3.6),
    alt="Twenty small structures in three rows, each hanging from a short grey bar, the chain. Top row, eight oily"
    " side chains: alanine, valine, leucine, isoleucine, methionine, phenylalanine, tryptophan, and proline, whose"
    " ring closes on the bar. Middle row, seven polar side chains without charge: glycine with one H, serine,"
    " threonine, cysteine, asparagine, glutamine, tyrosine. Bottom row, five that can carry a charge: aspartate and"
    " glutamate with a minus sign, lysine and arginine with a plus sign, histidine with a plus sign in brackets. The"
    " codes stand below each.")
def draw_opening_plate(c):
    inch(c)
    y = 0.0
    for name, letters, xs, kinds, high in ROWS:
        card(c, 0, y - high, 5.3, y, width=0.6)
        say(c, (0.06, y - 0.15), name, pos="right", gap=0)
        top = y - 0.13
        for a, x, k in zip(letters, xs, kinds, strict=True):
            if a == "P":
                spec = "; ".join(
                    f"{n} {p[0]:.4f},{p[1]:.4f}" for n, p in zip(["CA", "C5", "CD", "CG", "CB"], q, strict=True)
                )
                m = Mol(c, (x, top), spec, "C5-CD CD-CG CG-CB CB-CA", b=B)
                m.patch("CA CD CG CB C5", TONE[k], 0.5, r=0.07)
            else:
                m = Mol(c, (x, top), A + SIDE[a], RINGS.get(a, ""), b=B)
                m.patch(" ".join(n for n in m.xy if n != "C0"), TONE[k], 0.5, r=0.07)
            c.rounded_rect(x - 0.17, top - 0.022, x + 0.17, top + 0.022, 0.02, fill=tint("ink", 0.55), color=None)
            if a == "P":
                c.label((x - 0.17, top), r"\mathrm{N}", pos="left", gap=1.5)
            if a == "H":
                c.label(m["CD2"] + (0.1, 0.02), "(+)", pos="right", gap=0)
            say(c, (x, y - high + 0.09), f"{THREE[a]}, {a}")
        y -= high + 0.05
