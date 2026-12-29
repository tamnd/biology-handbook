"""L1, Chapter 1, fig:l1-01-scale-maps. Six made-up nests on a square of ground of 80 m, mapped with three sizes of
square."""

from _l1_01 import CODE, slab, w, words  # noqa: F401
from bhb.figlib import figure, tint

NESTS = [(0, 1), (1, 0), (2, 3), (5, 6), (4, 7), (7, 4)]      # column and row of the squares of 10 m, from 0
OFF = [(0.55, 0.45), (0.4, 0.6), (0.6, 0.5), (0.45, 0.4), (0.5, 0.55), (0.5, 0.45)]


@figure("l1-01-scale-maps", size=(w(1), 2.25), panels=3, cols=3, aspect="equal",
        alt="Three maps of the same square of ground, 80 metres on each side, with six dots for nests in the same places."
            " Panel a has squares of 10 metres, and 6 of the 64 squares are shaded. Panel b has squares of 20 metres, and"
            " 4 of the 16 squares are shaded. Panel c has squares of 40 metres, and 2 of the 4 squares are shaded. A scale"
            " bar of 20 metres stands under the first map.")
def scale_maps(a, b, c):
    for p, k, held, name in ((a, 1, 6, "squares of 10 m"), (b, 2, 4, "squares of 20 m"), (c, 4, 2, "squares of 40 m")):
        p.view(-0.1, 8.1, -1.25, 8.1)
        full = {(i // k, j // k) for i, j in NESTS}
        assert len(full) == held
        for i, j in full:
            slab(p, i * k, (i + 1) * k, j * k, (j + 1) * k, tint("accent", 0.6), edge=None)
        for q in range(0, 9, k):
            p.segment((q, 0), (q, 8), color="muted", width=0.6)
            p.segment((0, q), (8, q), color="muted", width=0.6)
        slab(p, 0, 8, 0, 8, None, width=1.0)
        for (i, j), (u, v) in zip(NESTS, OFF):
            p.circle((i + u, j + v), 0.2, fill="ink", color=None)
        p.caption = name
    a.segment((0, -0.7), (2, -0.7), color="ink", width=1.8)
    words(a, 2.1, -0.7, "20 m", pos="right", gap=2)
