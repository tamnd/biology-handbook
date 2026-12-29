"""M1, Chapter 14, fig:m1-14-opening-plate. The protease of HIV-1 with indinavir in its tunnel, drawn from entry 1HSG of
the Protein Data Bank: the whole enzyme, and the middle of the tunnel from the same side."""

import numpy as np
from _m1_14 import ENZ, INH, chain, frame, group, inch, lines, ribbon
from bhb.figlib import figure

A, B = chain("A"), chain("B")
OTHER = "muted"


def turned():
    """The flaps up, the two aspartates below, half A at the left."""
    asp = np.mean([group("ASP", ch)[1].mean(0) for ch in "AB"], axis=0)
    tips = np.mean([group("ILE", ch)[1].mean(0) for ch in "AB"], axis=0)
    up = tips - asp
    right = B["ca"].mean(0) - A["ca"].mean(0)
    right = right - (right @ up) * up / (up @ up)
    return frame(right, up)


def stick(residue, name, colour, half, keep=None):
    atoms, xyz = group(residue, name)
    on = [i for i, a in enumerate(atoms) if keep is None or a in keep]
    return [atoms[i] for i in on], xyz[on], colour, half


@figure("m1-14-opening-plate", size=(5.29, 2.85),
        alt="Two views of one protein from the same side. Panel a: a ribbon drawing of two equal halves, one plum and one"
            " grey, side by side. A tunnel runs between them, closed from above by two flaps of strands, and in it lies a"
            " small molecule drawn as orange sticks. Panel b: the middle of the tunnel, larger. The orange molecule lies"
            " across. One of its oxygens sits between the two aspartates 25, one from each half, below it. Above it one"
            " water molecule touches the tips of the two flaps.")
def draw(c):
    inch(c)
    turn = turned()
    drug = group("MK1")
    s = 0.0505
    ribbon(c, [(A, ENZ, 0.25), (B, OTHER, 0.35)], turn, (1.50, 1.12), s,
           small=[(*drug, INH, 0.55)])
    bar(c, 0.05, -0.02, s)
    lines(c, (1.5, -0.40), "(a) the whole enzyme", pos="center")
    mid = drug[1].mean(0)
    s2 = 0.135
    small = [(*drug, INH, 0.26)]
    for ch, col in (("A", ENZ), ("B", OTHER)):
        small.append(stick("ASP", ch, col, 0.26, ("CA", "CB", "CG", "OD1", "OD2")))
        small.append(stick("ILE", ch, col, 0.26, ("N", "CA", "CB", "CG1", "CG2", "CD1")))
    water = group("HOH")
    small.append((water[0], water[1], "water", 0.55))
    page = ribbon(c, [], turn, (4.22, 1.12), s2, small=small, centre=mid)
    marks(c, page, drug, water)
    lines(c, (4.22, -0.40), "(b) the middle of the tunnel", pos="center")


def bar(c, x, y, s):
    c.path([(x, y), (x + 10 * s, y)], color="ink", width=1.6)
    c.label((x + 5 * s, y), r"1\,\mathrm{nm}", pos="below", size="small", gap=2)


def marks(c, page, drug, water):
    """The hydrogen bonds in the middle, and the names."""
    hydroxyl = page(drug[1][drug[0].index("O2")])
    for ch in "AB":
        names, xyz = group("ASP", ch)
        for n in ("OD1", "OD2"):
            bond(c, hydroxyl, page(xyz[names.index(n)]), 0.05, 0.06)
        names, xyz = group("ILE", ch)
        bond(c, page(water[1][0]), page(xyz[names.index("N")]), 0.12, 0.06)
    x, y = page(water[1][0])
    c.path([(x - 0.13, y), (x - 0.62, y)], color="ink", width=0.6)
    lines(c, (x - 0.64, y), "water", pos="left", gap=1)
    asp = [page(group("ASP", ch)[1]).min(0) for ch in "AB"]
    lines(c, (hydroxyl[0], min(q[1] for q in asp) + 0.02), "aspartates 25", pos="below", gap=1)
    top = max(page(group("ILE", ch)[1])[:, 1].max() for ch in "AB")
    lines(c, (x + 0.08, top + 0.08), "tips of the flaps", pos="above", gap=0)


def bond(c, p, q, a, b):
    """A dotted hydrogen bond from p to q, a and b inches short of its ends."""
    d = (q - p) / np.linalg.norm(q - p)
    c.path([p + a * d, q - b * d], color="ink", width=0.8, dash="densely dotted")
