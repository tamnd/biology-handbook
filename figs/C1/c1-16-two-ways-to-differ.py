"""C1, Chapter 16, fig:two-ways-to-differ. Two ways that cells could come to differ: throw genes away, or switch them
on and off. Schematic, not to scale."""


from _c1_kit import inches, lines
from bhb.figlib import figure, tint

from _c1_16 import MATURE, cell, gene, w

CODE = "C1"


@figure("c1-16-two-ways-to-differ", size=(w(0.9), 2.75), alt="Two columns. Left column, headed throw away the genes it does not use: an egg with a full row of"
            " five blue genes, then a skin cell that holds only one gene, lit, beside four empty places, and a"
            " muscle cell that holds only another gene. Right column, headed keep them all, switch some on: the"
            " same egg, then a skin cell with the full row but only one gene lit, and a muscle cell with the full"
            " row but only another gene lit.")
def two_ways_to_differ(c):
    inches(c, w(0.9), 2.75)
    c.segment((2.31, 0.0), (2.31, 2.6), color="muted", width=0.6, dash="dashed")

    def genes(at, states):
        for i, st in enumerate(states):
            gene(c, (at[0] + 0.155 * (i - 2), at[1]), 0.125, 0.085, st, copy=st == "on")
    for x, title, rest, col in ((1.1, r"1 throw away the genes\\it does not use", "gone", "ink"),
                                (3.52, r"2 keep them all,\\switch some on", "off", "accent")):
        lines(c, (x, 2.42), title, color=col)
        c.circle((x, 1.68), 0.44, color="accent", width=1.2, fill=tint("accent", 0.92))
        genes((x, 1.68), ["plain"] * 5)
        c.text((x - 0.5, 1.72), "egg", pos="left")
        for side, lit, name in ((-1, 1, "skin cell"), (1, 3, "muscle cell")):
            u = x + 0.58 * side
            c.arrow((x + 0.28 * side, 1.26), (x + 0.44 * side, 1.1), width=1.1)
            cell(c, (u, 0.63), 0.44, MATURE, f"{name}", nucleus=False)
            genes((u, 0.6), ["on" if i == lit else rest for i in range(5)])
            c.text((u, 0.14), name, pos="below", gap=0)
