"""Helpers of the figures of F3, Chapter 9, "Elimination and addition"."""

from _f3_kit import Mol, dots, push


def leave(c, at, b=0.38, base=True, arrows="123", x="X"):
    """Two neighbouring carbons with a hydrogen up on the first and a leaving group down on the second, and a base over
    the hydrogen. Arrow 1 is the lone pair to the hydrogen, 2 the bond to the gap, 3 the bond to the leaving group."""
    m = Mol(
        c,
        at,
        f"C1:C 0,0; C2:C C1 0 - 1.25; H:H C1 90; C3 C1 170 /; C4 C1 215 >; X:{x} C2 -90; C5 C2 -10 >; C6 C2 35 /",
        b=b,
        width=1.2,
    )
    if base:
        p = m["H"] + (-0.55, 0.42)
        c.text(p, "B", pos="center", color="dna")
        dots(c, p + (0.13, -0.03), -15, "dna")
        if "1" in arrows:
            push(c, p + (0.2, -0.04), m["H"] + (-0.05, 0.11), bend=0.11)
    if "2" in arrows:
        push(c, m.mid("C1", "H", 0.5) + (0.04, 0), m.mid("C1", "C2", 0.55) + (0, 0.05), bend=0.12)
    if "3" in arrows:
        push(c, m.mid("C2", "X", 0.5) + (0.04, 0), m["X"] + (0.1, 0.03), bend=0.11)
    return m


def alkene(c, at, b=0.38):
    """The double bond that is left behind."""
    return Mol(
        c, at, "C1:C 0,0; C2:C C1 0 = 1.25; C3 C1 120; C4 C1 240; C5 C2 60; C6 C2 -60", b=b, width=1.2, hi="C1=C2"
    )


def gone(c, x, y):
    """What has left: the hydrogen on the base, and the leaving group with its pair."""
    Mol(c, (x, y + 0.2), "N:B+ 0,0; H:H N 0", b=0.34, width=1.2)
    m = Mol(c, (x + 0.16, y - 0.25), "X:X- 0,0")
    m.lone("X", 90)


def alcohol(c, at, b=0.38, side=1, hi="O C3-O H C2-H", lie=False):
    """Propan-2-ol with the OH and one hydrogen of the next carbon shown."""
    return Mol(c, at, "C1:H3C 0,0; C3:CH C1 0; O:OH C3 90; C2:CH2 C3 0 - 1.2; H:H C2 90", b=b, width=1.2, hi=hi)


def propene(c, at, b=0.38):
    """The alkene of the same chain."""
    return Mol(c, at, "C1:H3C 0,0; C3:CH C1 0; C2:CH2 C3 0 = 1.2", b=b, width=1.2, hi="C3=C2")
