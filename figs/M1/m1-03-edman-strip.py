"""M1, Chapter 3, fig:m1-03-edman-strip. One round of the Edman degradation in four panels."""

import math

from _m1_03 import CODE, Mol, card, chain, f, inch, lines, push, ring, say  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4


W, H = 2.58, 1.72


def rest(c, x, y, first, n, hi=""):
    m = Mol(c, (x, y), f"N:{first} 0,0; CA:CH N 0; R:R{n} CA 90; C:C CA 0; O:O C 90 =; N2:NH C 0; C9 N2 0", b=0.3, width=1.0, hi=hi)
    c.text((m["C9"][0] + 0.02, y), "chain", pos="right", gap=0)
    return m


@figure(
    "m1-03-edman-strip",
    size=(5.29, 3.58),
    alt=(
        "Four panels. Panel 1: a benzene ring with N double bond C double bond S above the amino end of a "
        "chain, H2N, CH with R1, C double bond O, NH, chain. A curved arrow runs from the nitrogen of the "
        "chain to the carbon between N and S. Panel 2: the tag is joined to the first residue, and a curved "
        "arrow runs from the sulfur to the carbon of the C double bond O. Panel 3: a ring of five atoms with "
        "S, C, N, CH with R1, and C double bond O carries the NH and the benzene ring. Beside it is the "
        "shorter chain, H2N, CH with R2, C double bond O, NH, chain. Panel 4: four rows of beads, each one "
        "bead shorter than the row above, and the bead that left stands at the side with its letter: F, V, N."
    ))
def edman_strip(c):
    inch(c)
    spots = [(0, H + 0.08), (W + 0.08, H + 0.08), (0, 0), (W + 0.08, 0)]
    for (x, y), n, words in zip(spots, "1234", ("couple", "cut", "part", "name and repeat"), strict=True):
        card(c, x, y, x + W, y + H)
        c.text((x + 0.08, y + H - 0.15), r"\strut\textbf{" + n + "}~" + words, pos="right", gap=0)
    # 1: the amino nitrogen attacks the carbon of N=C=S
    x, y = spots[0]
    ring(c, x + 0.3, y + 1.2, 0.16, turn=0)
    m = Mol(c, (x + 0.46, y + 1.2), "C0 0,0; N:N C0 0; C:C N 0 =; S:S C 0 =", b=0.3, width=1.0)
    p = rest(c, x + 0.62, y + 0.32, "H2N", 1)
    push(c, p["N"] + (0.02, 0.11), m["C"] + (-0.01, -0.1), bend=0.1)
    # 2: the sulfur attacks the carbon of C=O
    x, y = spots[1]
    ring(c, x + 0.24, y + 0.78, 0.15, turn=0)
    m = Mol(
        c,
        (x + 0.39, y + 0.78),
        "C0 0,0; N0:NH C0 0; C2:C N0 0; S:S C2 270 =; N:NH C2 0; CA:CH N 0; R:R1 CA 90; C:C CA 0; O:O C 90 =; N2:NH C 0; C9 N2 0 - 0.75",
        b=0.262,
        width=1.0,
    )
    c.text((m["C9"][0] + 0.01, y + 0.78), "chain", pos="right", gap=0)
    push(c, m["S"] + (0.08, -0.05), m["C"] + (0.0, -0.1), bend=-0.2)
    # 3: the ring with the first residue leaves the chain
    x, y = spots[2]
    ring(c, x + 0.433, y + 1.1, 0.15, turn=0)
    pent = {k: (0.79 * math.cos(math.radians(a)), 0.79 * math.sin(math.radians(a))) for k, a in (("C2", 180), ("N3", 108), ("C4", 36), ("C5", -36), ("S1", -108))}
    spec = "; ".join(f"{k}{':' + k[0] if k[0] != 'C' else ''} {u:.3f},{v:.3f}" for k, (u, v) in pent.items())
    m = Mol(
        c,
        (x + 1.42, y + 1.1),
        spec + "; NH:NH C2 180; C0 NH 180; R:R1 C4 36; O:O C5 -36 =",
        "C2=N3 N3-C4 C4-C5 C5-S1 S1-C2",
        b=0.3,
        width=1.0,
    )
    rest(c, x + 0.62, y + 0.24, "H2N", 2)
    # 4: each round takes one bead
    x, y = spots[3]
    seq = "FVNQHL"
    for k in range(4):
        yy = y + 1.3 - 0.33 * k
        chain(c, x + 1.02 + 0.23 * k, yy, seq[k:], 0.23, 0.095)
        if k:
            chain(c, x + 0.42, yy, seq[k - 1], 0.2, 0.095, fill=tint("accent", 0.6))
            c.arrow((x + 0.92 + 0.23 * (k - 1), yy), (x + 0.57, yy), color="muted", width=0.9)
