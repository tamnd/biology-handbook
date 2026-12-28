"""Helpers of the figures of F3, Chapter 12, "Enols, enolates and the carbon-carbon bond"."""

import numpy as np
from _f3_kit import Mol, ball, push
from bhb.figlib import BACK, tint


def ringed(c, m, p, q, r=0.13):
    """A round mark about the bond from p to q."""
    c.circle(m.mid(p, q), r, color="accent", fill=tint("accent", 0.85), width=0.9, layer=BACK)


def coa(c, s, left=False, color="ink"):
    """The block of coenzyme A at the right (or the left) of a sulfur atom at s."""
    d = -1 if left else 1
    c.segment((s[0] + 0.07 * d, s[1]), (s[0] + 0.14 * d, s[1]), width=1.2, color=color)
    x0, x1 = sorted((s[0] + 0.14 * d, s[0] + 0.5 * d))
    c.rounded_rect(x0, s[1] - 0.115, x1, s[1] + 0.115, 0.06, fill=tint("dna", 0.8), color="ink", width=0.9)
    c.text(((x0 + x1) / 2, s[1]), "CoA", pos="center")


def phosphate(c, m, *names):
    """A phosphate group as a ball at the atoms with these names."""
    for n in names:
        ball(c, m[n], 0.085, "P", "energy", 0.6)


TOP = "C1 0,0; O1:O C1 0; CP1 O1 0; C2 C1 270; "
TAIL = "C5 C4 270; O5:OH C5 0; C6 C5 270; O6:O C6 0; CP6 O6 0"


def bisphosphate(c, at, b=0.27, o4="OH", h4=False, far=1.0):
    """Fructose 1,6-bisphosphate as an open chain that stands upright, with carbon one at the top."""
    m = Mol(
        c,
        at,
        TOP
        + f"O2:O C2 0 =; C3 C2 270; O3:HO C3 180; C4 C3 270; O4:{'O' if h4 else o4} C4 0 - {far}; "
        + ("HX:H O4 0; " if h4 else "")
        + TAIL,
        b=b,
        width=1.1,
        hi="O4 C4-O4" + (" HX O4-HX" if h4 else ""),
    )
    phosphate(c, m, "CP1", "CP6")
    return m


def enediol(c, at, b=0.27, far=1.0):
    """The enolate that is the top half of the cut sugar."""
    m = Mol(c, at, TOP + f"O2:O- C2 0 - {far}; C3 C2 270 =; O3:HO C3 210; H3:H C3 330", b=b, width=1.1, hi="O2 C2-O2")
    phosphate(c, m, "CP1")
    return m


def dhap(c, at, b=0.27, **kw):
    m = Mol(c, at, TOP + "O2:O C2 0 =; C3 C2 270; O3:OH C3 0", b=b, width=1.1, **kw)
    phosphate(c, m, "CP1")
    return m


def triose(c, at, b=0.27, **kw):
    """Glyceraldehyde 3-phosphate, upright; its carbons have the numbers of the hexose, 4 to 6."""
    m = Mol(c, at, "C4 0,0; O4:O C4 30 =; H4:H C4 150; " + TAIL, b=b, width=1.1, **kw)
    phosphate(c, m, "CP6")
    return m


def beads(c, x, y, n, d=0.2, r=0.055, ends="", hot=(), start=0):
    """A row of n carbon atoms as balls, with a phosphate at the ends that `ends` names (l, r)."""
    pts = [(x + d * i, y) for i in range(n)]
    if "l" in ends:
        c.segment((x - d, y), pts[0], width=1.2)
    if "r" in ends:
        c.segment(pts[-1], (pts[-1][0] + d, y), width=1.2)
    c.segment(pts[0], pts[-1], width=1.2)
    for i, p in enumerate(pts):
        c.circle(p, r, fill="accent" if i in hot else tint("ink", 0.45), color="ink", width=0.8)
    if "l" in ends:
        ball(c, (x - d, y), 0.085, "P", "energy", 0.6)
    if "r" in ends:
        ball(c, (pts[-1][0] + d, y), 0.085, "P", "energy", 0.6)
    return pts


def takes(c, m, h, a, at, turn, up=0.05, bend=0.08):
    """A base at the place `at` takes the hydrogen h from the atom a of m: two arrows."""
    n = Mol(c, at, "D1:B 0,0", base="dna")
    q = n.lone("D1", turn, color="accent")
    d = m[h] - q
    push(c, q + 0.05 * d / np.linalg.norm(d), m[h] - 0.1 * d / np.linalg.norm(d), bend=bend)
    v = m[h] - m[a]
    v = np.array([-v[1], v[0]]) / np.linalg.norm(v) * (1 if up > 0 else -1)
    push(c, m.mid(a, h, 0.58) + 0.045 * v, m[a] + 0.115 * v, bend=-0.09 if up > 0 else 0.09)
