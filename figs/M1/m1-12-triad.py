"""M1, Chapter 12, fig:m1-12-triad. The catalytic triad of chymotrypsin, from the coordinates of entry 4CHA: its place
in the fold, and the three side chains enlarged with two measured distances."""

import numpy as np
from _m1_12 import MINUS, PLUS, POLAR, facing, fold, load, middle, sticks
from bhb.figlib import bio, figure

THREE = (("B", 102, "ASP", MINUS), ("B", 57, "HIS", PLUS), ("C", 195, "SER", POLAR))
A = 1e-4


@figure("m1-12-triad", size=(5.29, 2.6), panels=2, share=False, ratios=(1, 1.25),
        alt="Panel a: chymotrypsin as a ribbon with the three side chains of the triad as thick sticks between two"
            " barrels of strands. Panel b: from left to right aspartate 102 with a minus sign, the ring of histidine"
            " 57 and serine 195. A dashed line of 0.26 nanometres joins the aspartate and the histidine, and one of"
            " 0.28 nanometres joins the histidine and the oxygen of the serine.")
def draw(a, b):
    atoms, chains = load("4CHA")
    ca = {ch["first"] + i: np.array(p) for ch in chains for i, p in enumerate(ch["ca"])}
    halves = [np.mean([p for n, p in ca.items() if lo <= n <= hi], axis=0) for lo, hi in ((27, 112), (133, 230))]
    front = atoms["C", 195, "OG"] - middle("4CHA")
    atoms, put = fold(a, "4CHA", facing(np.zeros(3), front, np.cross(front, halves[1] - halves[0])))
    for chain, n, kind, tone in THREE:
        sticks(a, lambda x: put(atoms[chain, n, x]), kind, tone, s=1.25)
    bio.scale_bar(a, (-10 * A, -29 * A), 20 * A)
    a.caption = "its place in the fold"

    left, right = atoms["B", 102, "OD1"], atoms["C", 195, "OG"]
    ring = np.array([atoms["B", 57, n] for n in ("CG", "ND1", "CE1", "NE2", "CD2")])
    x = right - left
    z = np.cross(ring[0] - ring[2], ring[1] - ring[3])
    turn = facing(np.zeros(3), z, np.cross(z, x))
    mid = ring.mean(axis=0)
    turn = turn if (turn @ (atoms["B", 57, "CB"] - mid))[1] > 0 else np.diag([1.0, -1.0, -1.0]) @ turn
    place = lambda p: (turn @ (p - mid))[:2]
    for chain, n, kind, tone in THREE:
        sticks(b, lambda q: place(atoms[chain, n, q]), kind, tone, s=2.6, r=1.9)
    for p, q, word, pos, by in ((atoms["B", 102, "OD1"], atoms["B", 57, "ND1"], "0.26 nm", "below", (0.35, -0.1)),
                                (atoms["B", 57, "NE2"], atoms["C", 195, "OG"], "0.28 nm", "above right", (-0.1, 0.1))):
        u, v = place(p), place(q)
        b.path([u + 0.18 * (v - u), v - 0.18 * (v - u)], color="ink", width=1.2, dash="dashed")
        b.text((u + v) / 2 + by, word, pos=pos, size="small", gap=3)
    for (chain, n, kind, _), word in zip(THREE, ("Asp 102", "His 57", "Ser 195"), strict=True):
        pts = np.array([place(p) for k, p in atoms.items() if k[1] == n and k[2] not in ("N", "C", "O")])
        if n == 57:
            b.text(place(atoms[chain, n, "CB"]) + (0.45, 0), word, pos="right", size="small", gap=2)
        else:
            b.text((pts[:, 0].mean(), pts[:, 1].min()), word, pos="below", size="small", gap=6)
    o = place(atoms["B", 102, "OD2"])
    b.label((o[0] - 0.55, o[1] + 0.25), "-", pos="center", size="large")
    b.caption = "enlarged"
