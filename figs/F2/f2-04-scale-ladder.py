"""F2, Chapter 4, fig:scale-ladder. Shape matters at every scale. The bend of a water molecule, the kink in a fat
tail, the fold of a protein and the twist of DNA are all shapes in space. Not to scale."""

import math

from _f2_04 import w
from _f2_kit import Part
from bhb.figlib import bio, figure, mol

HALF = math.radians(104.5) / 2


@figure("f2-04-scale-ladder", size=(w(1), 2.1),
        alt="Four icons in a row, not to scale. One, a bent water molecule, labelled water. Two, a fat chain with a"
            " kink where a double bond bends it, labelled a fat tail. Three, a folded protein drawn as a looping"
            " ribbon, labelled a protein. Four, a short stretch of the DNA double helix, labelled DNA. A label over"
            " all four reads shape in space.")
def scale_ladder(c):
    xs = [0.45, 1.75, 3.15, 4.55]
    # 1: bent water
    o = (xs[0], 0.18)
    ends = [(o[0] + s * 0.4 * math.sin(HALF), o[1] - 0.4 * math.cos(HALF)) for s in (-1, 1)]
    for h in ends:
        c.segment(o, h, color="ink", width=1.4)
        c.circle(h, 0.09, fill="light", color="ink", width=0.8)
    c.circle(o, 0.15, fill="energy", color="ink", width=1.0)
    # 2: a fat tail, a zigzag chain with a kink where its double bond sits
    x, y, deg, chain = xs[1] - 0.3, 0.62, -90, [(xs[1] - 0.3, 0.62)]
    for i in range(14):
        if i == 7:
            deg += 50
        a = math.radians(deg + (32 if i % 2 else -32))
        x, y = x + 0.12 * math.cos(a), y + 0.12 * math.sin(a)
        chain.append((x, y))
    c.path(chain, color="membrane", width=1.8)
    (ax, ay), (bx, by) = chain[7], chain[8]
    dx, dy = (by - ay) * 0.35, (ax - bx) * 0.35
    c.segment((ax + dx, ay + dy), (bx + dx, by + dy), color="membrane", width=1.2)
    c.text((bx + 0.12, by + 0.1), "kink", pos="right")
    # 3 and 4: a folded protein and a turn and a half of DNA, each at a scale of its own
    mol.ribbon(Part(c, (xs[2], 0.05), 230.0), "lysozyme", level=1)
    mol.dna(Part(c, (xs[3], 0.05), 250.0), angle=90, level=1, pairs=16)
    for x, name in zip(xs, ("water", "a fat tail", "a protein", "DNA"), strict=True):
        c.text((x, -0.75), name, pos="below")
    c.text((2.5, 0.85), "shape in space", pos="above")
    bio.not_to_scale(c, (2.5, -0.98))
