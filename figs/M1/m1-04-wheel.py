"""M1, Chapter 4, fig:m1-04-wheel (section 6). The helix of the B1 domain of protein G from its end, and a strand from its edge, with the kinds of side chains."""

import math

import numpy as np

from _m1_04 import gb1, head, inch, say
from bhb.figlib import figure, tint

W, H = 5.29, 2.95
ONE = dict(ALA="A", GLU="E", LYS="K", VAL="V", PHE="F", GLN="Q", TYR="Y", ASN="N", ASP="D", THR="T", LEU="L", ILE="I", GLY="G", MET="M", TRP="W")
OILY, PLUS, MINUS = "AVLIFMW", "KR", "DE"


def bead(c, p, one, number, r=0.135):
    """A side chain as a ball with its letter; oily, polar, plus or minus."""
    fam = "series1" if one in OILY else "series3" if one in PLUS else "series4" if one in MINUS else "series2"
    c.circle(p, r, fill=tint(fam, 0.5), color="ink", width=0.9)
    c.text(p, f"{one}{number}")


def sign(c, p, one):
    if one in PLUS + MINUS:
        c.label(p, "+" if one in PLUS else "-", pos="center")


@figure("m1-04-wheel", size=(W, H), alt="Left: a circle that stands for a helix seen from its end. Fourteen side chains stand round it, 100 degrees apart. Those that point down to the sheet, "
        "alanine 23, 26 and 34, phenylalanine 30 and tyrosine 33, are mostly oily; those that point up to the water are mostly polar or charged. Right: a strand from its edge, residues 3 to 7. "
        "Tyrosine 3, leucine 5 and leucine 7 point up to the helix, lysine 4 and isoleucine 6 point down to the water.")
def wheel(c):
    inch(c)
    c.view(0, W, 0, H)
    ch, name, _ = gb1()
    head(c, 1.45, H - 0.14, "The helix from its end")
    head(c, 4.15, H - 0.14, "A strand from its edge")
    at, r = np.array([1.45, 1.42]), 0.42
    c.circle(at, r, fill=tint("muted", 0.85), color="ink", width=1.2)
    start = -90 - (26 - 23) * 100 - 25
    seen = []
    for i in range(23, 37):
        a = math.radians(start + 100 * (i - 23))
        d = np.array([math.cos(a), math.sin(a)])
        q = 0.62
        while any(np.linalg.norm(at + q * d - s) < 0.285 for s in seen):
            q += 0.02
        p = at + q * d
        seen.append(p)
        c.segment(at + r * d, p - 0.135 * d, color="muted", width=1.0)
        one = ONE[name[i]]
        bead(c, p, one, i)
        sign(c, p + 0.20 * d, one)
    c.text(at, "helix")
    say(c, 1.45, 0.14, "sheet side")
    x0, y = 3.25, 1.42
    pts = [np.array([x0 + 0.42 * k, y + (0.12 if k % 2 == 0 else -0.12)]) for k in range(5)]
    c.path([pts[0] - [0.22, 0.12], *pts, pts[-1] + [0.22, -0.12]], color="ink", width=2.2)
    for k, i in enumerate(range(3, 8)):
        m = 1 if k % 2 == 0 else -1
        p = pts[k] + [0, 0.40 * m]
        c.segment(pts[k], p - [0, 0.135 * m], color="muted", width=1.2)
        bead(c, p, ONE[name[i]], i)
        sign(c, p + [0.21, 0], ONE[name[i]])
    say(c, 4.12, 2.34, "helix side")
    say(c, 4.12, 0.54, "water side")
