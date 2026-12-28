"""Helpers of the figures of F3, Chapter 11, "Acyl transfer"."""

import numpy as np
from _f3_kit import Mol, dots, push
from bhb.figlib import BACK, tint

BENZENE = "C1 0,1; C2 0.866,0.5; C3 0.866,-0.5; C4 0,-1; C5 -0.866,-0.5; C6 -0.866,0.5"
BENZENE_BONDS = "C1-C2 C2=C3 C3-C4 C4=C5 C5-C6 C6=C1"


def acyl(c, at, x="", b=0.36, chain="R", more="", shade=True, k=0.8, **kw):
    """An acyl group with the group x on it; the acyl part has a tint."""
    m = Mol(
        c,
        at,
        f"C:C 0,0; O:O C 90 =; R1:{chain} C 210" + (f"; X:{x} C 330" if x else "") + more,
        b=b,
        **{"width": 1.2, **kw},
    )
    if shade:
        m.patch("C O R1", "dna", k=k, r=0.11)
    return m


def halfstep(c, at, b=0.36, arrows=False, nu="Nu", lg="L", chain="R"):
    """The tetrahedral intermediate; with arrows=True its oxygen makes the double bond again and the group leaves."""
    m = Mol(c, at, f"C:C 0,0; O:O- C 90; R1:{chain} C 200 /; N:{nu} C 245 >; L:{lg} C -20", b=b, width=1.2, hi="N C-N")
    q = m.lone("O", 180, color="accent" if arrows else "ink")
    m.lone("O", 90)
    dots(c, m["O"] + (0.17, -0.01), 0, "ink")
    if arrows:
        push(c, q + (-0.02, -0.04), m.mid("C", "O", 0.45) + (-0.03, 0), bend=-0.1)
        push(c, m.mid("C", "L", 0.5) + (0, 0.05), m["L"] + (0.0, 0.11), bend=0.12)
    return m


def comes(c, at, b=0.36, chain="R", x="L"):
    """A nucleophile below an acyl group, with the two arrows of the addition."""
    m = acyl(c, at, x, b, chain, shade=False)
    n = Mol(c, m["C"] + (0.0, -0.56), "N:Nu- 0,0", base="dna")
    q = n.lone("N", 90, color="accent")
    push(c, q + (-0.03, 0.04), m["C"] + (-0.03, -0.1), bend=0.05)
    push(c, m.mid("C", "O", 0.5) + (0.05, 0), m["O"] + (0.11, -0.02), bend=-0.12)
    return m


def soft(points, n=3):
    """A closed outline with its corners cut round."""
    p = np.asarray(points, float)
    for _ in range(n):
        q = np.roll(p, -1, axis=0)
        p = np.stack([0.8 * p + 0.2 * q, 0.2 * p + 0.8 * q], axis=1).reshape(-1, 2)
    return [tuple(v) for v in p]


def enzyme(c, x0, y0, x1, y1, deep, low, high, up=False):
    """An enzyme with a pocket that opens to the left, from the height low to high, and goes in to the place deep. With
    up=True the pocket opens to the top, from the place low to high, and goes down to the height deep."""
    if up:
        c.path(
            soft([(x0, y0), (x1, y0), (x1, y1), (high, y1), (high, deep), (low, deep), (low, y1), (x0, y1)]),
            closed=True,
            fill=tint("protein", 0.82),
            color="protein",
            width=1.0,
            layer=BACK,
        )
        return
    c.path(
        soft([(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, high), (deep, high), (deep, low), (x0, low)]),
        closed=True,
        fill=tint("protein", 0.82),
        color="protein",
        width=1.0,
        layer=BACK,
    )


def aspirin(c, at, b=0.25, **kw):
    """Aspirin, with the acetyl ester at the top right and the acid at the left."""
    return Mol(
        c,
        at,
        BENZENE + "; O:O C1 90; C:C O 30; O1:O C 90 =; M:CH3 C -30; C7 C6 150; O7:O C7 90 =; O8:HO C7 210",
        BENZENE_BONDS,
        b=b,
        **{"hi": "C O1 M C=O1 C-M", **kw},
    )


def salicylate(c, at, b=0.25, **kw):
    return Mol(c, at, BENZENE + "; O:OH C1 90; C7:-OOC C6 150", BENZENE_BONDS, b=b, **kw)
