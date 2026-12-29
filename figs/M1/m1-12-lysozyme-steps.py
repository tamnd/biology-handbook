"""M1, Chapter 12, fig:m1-12-lysozyme-steps. The three steps by which lysozyme cuts the bond between two sugar rings,
with the electron pairs that move."""

from _m1_12 import ENZ, MINUS, SUB, Mol, inch, push
from bhb.figlib import BACK, figure, tint

PANELS = 3
C1 = (0.86, 0.92)  # the carbon that is attacked


def ring(c, at, base=SUB):
    """A sugar ring seen from the side, its near edge below: C1 at the right corner, C4 at the left, the ring oxygen
    behind."""
    x, y = at
    p = {"C1": (0.27, 0.0), "O5": (0.13, 0.15), "C5": (-0.14, 0.15), "C4": (-0.27, 0.0), "C3": (-0.15, -0.13),
         "C2": (0.13, -0.13)}
    return Mol(c, (0, 0), "; ".join(f"{n} {x + a:.3f},{y + b:.3f}" for n, (a, b) in p.items()),
               rings="C1-O5 O5-C5 C5-C4 C4-C3 C3-C2 C2-C1", b=1.0, base=base)


def site(c, charged=False, bonded=False):
    """The cleft: glutamic acid 35 above, aspartate 52 below. An acid with its proton has a pale round, one without
    has the round of a negative group."""
    inch(c, 0.945)
    c.spline([(0.02, 1.62), (0.20, 1.72), (0.86, 1.70), (1.52, 1.72), (1.70, 1.64), (1.62, 1.95), (0.86, 2.0),
              (0.10, 1.95)], closed=True, color=tint(ENZ, 0.35), width=0.8, fill=tint(ENZ, 0.8), layer=BACK)
    c.spline([(0.02, 0.30), (0.24, 0.17), (0.86, 0.19), (1.50, 0.17), (1.70, 0.28), (1.64, -0.04), (0.86, -0.10),
              (0.08, -0.04)], closed=True, color=tint(ENZ, 0.35), width=0.8, fill=tint(ENZ, 0.8), layer=BACK)
    c.circle((0.72, 1.53), 0.25, fill=MINUS if charged else tint("series4", 0.86), color=None, layer=BACK)
    glu = Mol(c, (0, 0), ("O1:O-" if charged else "O1") + " 0.80,1.45; C1 0.74,1.63; O2 0.56,1.60; C2 0.74,1.80"
              + ("" if charged else "; H1 0.89,1.28"), rings="O1-C1 C1=O2 C1-C2" + ("" if charged else " O1-H1"),
              b=1.0, base=ENZ)
    c.circle((0.95, 0.42), 0.25, fill=tint("series4", 0.86) if bonded else MINUS, color=None, layer=BACK)
    Mol(c, (0, 0), ("O1" if bonded else "O1:O-") + " 0.86,0.52; C1 0.91,0.34; O2 1.09,0.40; C2 0.88,0.13",
        rings="O1-C1 C1=O2 C1-C2", b=1.0, base=ENZ)
    c.text((0.22, 1.83), "Glu", pos="center", size="small", color=ENZ)
    c.text((0.22, 0.04), "Asp", pos="center", size="small", color=ENZ)
    return glu


@figure("m1-12-lysozyme-steps", size=(5.08, 2.35), panels=PANELS, share=True,
        alt="Three panels. The cleft of lysozyme is plum, with glutamic acid 35 at the top and aspartate 52 at the"
            " bottom, and the sugar chain runs between them in blue. One: glutamic acid 35 gives its hydrogen to the"
            " oxygen between two sugar rings, and aspartate 52 attacks the carbon of the left ring from below. Two:"
            " the left ring is joined to aspartate 52, the right ring has left, and glutamate 35 takes a hydrogen of"
            " a water molecule, whose oxygen attacks the same carbon from above. Three: the left ring has a new"
            " hydroxyl group on its upper side, and both acids are as before.")
def draw(one, two, three):
    left = (C1[0] - 0.27, C1[1])
    site(one)
    ring(one, left)
    ring(one, (1.42, 0.98))
    Mol(one, (0, 0), f"C1 {C1[0]},{C1[1]}; O1 0.98,1.13; C4 1.15,0.98", rings="C1-O1 O1-C4", b=1.0, base=SUB)
    push(one, (0.90, 1.03), (0.83, 1.22), 0.07)
    push(one, (0.905, 1.375), (0.875, 1.48), -0.03)
    push(one, (0.90, 0.60), (0.885, 0.88), -0.05)
    one.caption = "a proton and a pair"

    site(two, charged=True, bonded=True)
    ring(two, left)
    two.path([(C1[0], C1[1]), (0.86, 0.60)], color=SUB, width=0.9)
    Mol(two, (0, 0), "O1 1.03,1.14; H1 0.93,1.31; H2 1.21,1.21", rings="O1-H1 O1-H2", b=1.0)
    push(two, (0.735, 1.39), (0.865, 1.30), 0.05)
    push(two, (0.95, 1.21), (0.865, 0.95), -0.04)
    push(two, (0.88, 0.76), (0.93, 0.59), 0.05)
    two.caption = "sugar on the enzyme"

    site(three)
    ring(three, left)
    Mol(three, (0, 0), f"C1 {C1[0]},{C1[1]}; O1 0.99,1.09; H1 1.16,1.15", rings="C1-O1 O1-H1", b=1.0)
    three.caption = "free again"
