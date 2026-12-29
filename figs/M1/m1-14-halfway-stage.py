"""M1, Chapter 14, fig:m1-14-halfway-stage. The peptide bond, the halfway stage of its cut, and the middle of indinavir,
between the two aspartates of the protease of HIV."""

from _m1_14 import ENZ, INH, SUB, Mol, inch, lines
from bhb.figlib import BACK, figure, tint

B = 0.26


def aspartates(c, x, y, acid):
    """The two aspartates 25 at the floor of the tunnel; acid is the side (0 left, 1 right) with the proton."""
    c.polygon([(x - 0.80, y - 0.50), (x - 0.80, y + 0.04), (x - 0.60, y - 0.18), (x + 0.60, y - 0.18), (x + 0.80, y + 0.04),
               (x + 0.80, y - 0.50)], fill=tint(ENZ, 0.78), color=ENZ, width=0.9, layer=BACK)
    for k, s in enumerate((-1, 1)):
        word = ("OH" if s < 0 else "HO") if k == acid else "O-"
        Mol(c, (x + 0.42 * s, y - 0.02), f"C1 0,0; C2 C1 270 - 0.75; O1:O C1 {90 - 60 * s} =; O2:{word} C1 {90 + 55 * s}",
            b=B, base=ENZ)


@figure("m1-14-halfway-stage", size=(5.29, 2.55),
        alt="Three panels, each with the two aspartates 25 on a plum floor. Panel a, blue: a peptide bond above a water"
            " molecule; the carbon has a double-bonded oxygen. Panel b, blue: the halfway stage; the same carbon has four"
            " single bonds, two of them to O-H groups, and the nitrogen is still joined to it. Panel c, orange: the middle of"
            " indinavir; a carbon with one O-H group and one hydrogen, and a carbon with two hydrogens in the place of the"
            " nitrogen.")
def draw(c):
    inch(c)
    w = 1.80
    y, top = 0.62, 1.62
    for k in range(3):
        x = 0.82 + w * k
        aspartates(c, x, y, acid=1 if k != 1 else 0)
        if k == 0:
            Mol(c, (x - 0.13, top), "C1 0,0; O:O C1 90 =; N:NH C1 -30; R1:R C1 210; R2:R N 30", b=B, base=SUB, side={"N": "below"})
            Mol(c, (x, 1.14), "O:H2O 0,0", b=B, base="ink")
        elif k == 1:
            Mol(c, (x - 0.13, top - 0.08), "C1 0,0; O:OH C1 90; N:NH C1 0; R1:R C1 180; R2:R N 30; O2:OH C1 270", b=B,
                base=SUB, side={"N": "below"})
        else:
            Mol(c, (x - 0.13, top - 0.08), "C1 0,0; H:H C1 90; C2:CH2 C1 0; R1:R C1 180; R2:R C2 30; O2:OH C1 270", b=B,
                base=INH, side={"C2": "below"})
    for k, word in enumerate(("(a) peptide|and water", "(b) halfway|stage", "(c) middle|of indinavir")):
        lines(c, (0.82 + w * k, 0.0), word, pos="below")
