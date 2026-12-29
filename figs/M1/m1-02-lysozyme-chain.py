"""M1, Chapter 2, fig:m1-02-lysozyme-chain. The 129 residues of hen egg-white lysozyme as beads (UniProt P00698)."""

import numpy as np
from _m1_02 import CODE, KIND, SEQ, bead, inch, kind, say, sign  # noqa: F401
from bhb.figlib import figure

COUNT = {k: sum(kind(a) == k for a in SEQ) for k in KIND}
assert len(SEQ) == 129 and COUNT == {"oily": 45, "polar": 57, "plus": 18, "minus": 9}, COUNT


@figure("m1-02-lysozyme-chain",
    size=(5.33, 2.75),
    alt="A chain of 129 beads in five rows that snake from the N end at the upper left to the C end. Each bead holds"
    " one letter. Beads are oily, polar, positive with a plus sign above, or negative with a minus sign above. The"
    " kinds are mixed along the whole chain. A key counts them: 45 oily, 57 polar, 18 that can be positive, 9 that can"
    " be negative.")
def draw_lysozyme_chain(c):
    inch(c)
    per, dx, dy, r = 26, 0.194, 0.41, 0.09
    at = []
    for i in range(len(SEQ)):
        row, k = divmod(i, per)
        at.append((dx * (k if row % 2 == 0 else per - 1 - k), -dy * row))
    for i in range(1, len(SEQ)):
        p, q = at[i - 1], at[i]
        if p[1] == q[1]:
            c.segment(p, q, width=0.9)
        else:
            s = 1 if p[0] > 1 else -1
            t = np.linspace(np.pi / 2, -np.pi / 2, 30)
            c.path([(p[0] + s * 0.14 * np.cos(v), p[1] - dy / 2 + dy / 2 * np.sin(v)) for v in t], width=0.9)
    for p, a in zip(at, SEQ, strict=True):
        bead(c, p, a, r)
        if kind(a) in ("plus", "minus"):
            sign(c, (p[0], p[1] + 0.155), "+" if kind(a) == "plus" else "-", 0.052)
    say(c, (-0.09, 0.17), "N", pos="above", gap=0, color="muted")
    say(c, (at[-1][0] + 0.16, at[-1][1]), "C", pos="right", gap=0, color="muted")
    y = -dy * 4 - 0.38
    for x, k, words in (
        (0.0, "oily", "45 oily"),
        (1.05, "polar", "57 polar"),
        (2.2, "plus", "18 can be positive"),
        (3.75, "minus", "9 can be negative"),
    ):
        c.circle((x, y), r, fill=KIND[k], color="ink", width=0.7)
        if k in ("plus", "minus"):
            sign(c, (x, y), "+" if k == "plus" else "-", 0.052)
        say(c, (x + 0.15, y), words, pos="right", gap=0)
