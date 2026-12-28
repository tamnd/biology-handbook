"""E1, Chapter 7, fig:e1-07-buri-bottles. The number of bottles with each count of bw75 copies in the generations 1, 10
and 19 of the first series of Buri (1956, Table 13). The end bars are the total numbers of bottles with one allele."""

from _e1_07 import CODE, sheet, w, words  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib import physics as ph

GEN1 = [0] * 7 + [1, 0, 0, 0, 2, 5, 8, 10, 13, 22, 9, 14, 14, 7, 1, 1] + [0] * 10
GEN10 = [7, 2, 4, 3, 5, 0, 3, 1, 4, 2, 3, 2, 4, 5, 3, 4, 3, 6, 7, 4, 5, 2, 1, 5, 1, 2, 2, 1, 2, 2, 2, 2, 8]
GEN19 = [30, 2, 0, 3, 1, 2, 0, 5, 2, 3, 1, 1, 1, 5, 2, 0, 0, 2, 0, 2, 2, 3, 2, 1, 2, 2, 1, 0, 0, 0, 0, 4, 28]
SIZE = (w(0.95), 3.6)


@figure("e1-07-buri-bottles", size=SIZE, aspect="equal",
        alt="Three histograms, one above the other, on the same axis: the number of orange copies in a bottle from 0 to"
            " 32. The height is the number of bottles. In generation 1 there is one hill from 7 to 22 with its top at"
            " 16. In generation 10 low bars spread over all counts, and the bars at 0 and at 32 have grown to 7 and 8."
            " In generation 19 the bar at 0 is 30 and the bar at 32 is 28, with low bars of 5 or fewer between them.")
def buri_bottles(c):
    wid, _ = sheet(c, *SIZE)
    left, right = 0.42, wid - 0.1
    for y0, gen, bins in ((2.42, 1, GEN1), (1.4, 10, GEN10), (0.38, 19, GEN19)):
        assert len(bins) == 33 and sum(bins) == 107, (gen, sum(bins))
        f = ph.Frame(c, (-0.7, 32.7), (0, 32), box=(left, y0, right, y0 + 0.8))
        for t in (10, 20, 30):
            c.segment(f(-0.7, t), f(32.7, t), color="light", width=0.5)
            c.label(f(-0.7, t), str(t), pos="left", size="footnotesize", gap=2.6, tick=True)
        for k, n in enumerate(bins):
            if n:
                end = k in (0, 32)
                c.polygon([f(k - 0.4, 0), f(k + 0.4, 0), f(k + 0.4, n), f(k - 0.4, n)],
                          fill="accent" if end else tint("accent", 0.55), color="ink", width=0.5)
        c.segment((left, y0), (right, y0), width=0.6)
        words(c, (left + right) / 2, y0 + 0.86, f"generation {gen}")
        if gen == 19:
            for t in (0, 8, 16, 24, 32):
                c.tick(f(t, 0), (0, 1))
                c.label(f(t, 0), str(t), pos="below", size="footnotesize", gap=2.6, tick=True)
    words(c, 0.02, 3.4, "bottles", pos="right")
    words(c, (left + right) / 2, 0.06, "orange copies in a bottle")
