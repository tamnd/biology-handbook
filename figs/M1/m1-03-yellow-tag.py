"""M1, Chapter 3, fig:m1-03-yellow-tag. The yellow reagent on the first residue, before and after hot acid."""

import math

from _m1_03 import CODE, YELLOW, Mol, chain, f, flag, inch, say  # noqa: F401
from bhb.figlib import BACK, figure

RING = "C1 1,0; C2 0.5,0.866; C3 -0.5,0.866; C4 -1,0; C5 -0.5,-0.866; C6 0.5,-0.866; N2:NO2 C2 60; N4:O2N C4 180"
BONDS = "C1=C2 C2-C3 C3=C4 C4-C5 C5=C6 C6-C1"


def start(c, x, y, first, hi="", tail=""):
    """The amino end of a chain; the word chain stands for the rest."""
    m = Mol(c, (x, y), f"N:{first} 0,0; CA:CH N 0; R:R1 CA 90; C:C CA 0; O:O C 90 =; N2:NH C 0; C9 N2 0{tail}", b=0.33, width=1.1, hi=hi)
    c.text((m["C9"][0] + 0.02, y), "chain", pos="right", gap=0)
    return m


@figure(
    "m1-03-yellow-tag",
    size=(5.29, 3.5),
    alt=(
        "Panel a: on the left a benzene ring with a fluorine and two nitro groups, plus the amino end of a "
        "chain, drawn as H2N, CH with R1, C double bond O, NH and chain. An arrow leads to the product on the "
        "right, in which the ring sits on the nitrogen of the first residue. HF has left. Panel b: a chain of "
        "six beads with letters F, V, N, Q, H, L. A yellow flag sits on the first bead F. An arrow marked hot "
        "acid leads to six single beads, and the flag still sits on F."
    ))
def yellow_tag(c):
    inch(c)
    yellow = "#FBE7A1"

    def dnp(x, y, more, hi=""):
        pts = [(x + 0.27 * math.cos(math.radians(60 * k)), y + 0.27 * math.sin(math.radians(60 * k))) for k in range(6)]
        c.polygon(pts, fill=yellow, color=None, layer=BACK)
        return Mol(c, (x, y), f"{RING}{more}", BONDS, b=0.27, width=1.1, hi=hi)

    say(c, 0.0, 3.2, "(a)", pos="right")
    y = 2.95
    dnp(1.0, y, "; F1:F C1 0")
    c.label((1.88, y), "+", pos="center")
    start(c, 2.35, y, "H2N")
    c.arrow((2.6, 2.52), (2.6, 2.16), width=1.2)
    c.text((2.68, 2.34), "in a mild base", pos="right")
    y = 1.68
    m = dnp(1.0, y, "")
    p = start(c, 1.66, y, "NH")
    c.segment(m["C1"], (p["N"][0] - 0.1, y), color="accent", width=2.2)
    c.label((3.85, y), r"+\;" + f("HF"), pos="center")
    say(c, 0.0, 0.78, "(b)", pos="right")
    y = 0.5
    a = chain(c, 0.42, y, "FVNQHL", 0.25, 0.1)
    flag(c, a[0][0], y + 0.1)
    c.arrow((2.02, y), (2.86, y), width=1.2)
    c.text((2.44, y + 0.04), "hot acid", pos="above")
    for k, one in enumerate("FVNQHL"):
        chain(c, 3.1 + 0.37 * k, y - 0.07 * (k % 2), one, 0.2, 0.1)
    flag(c, 3.1, y + 0.1)
