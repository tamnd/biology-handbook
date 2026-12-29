"""B1, Chapter 9, fig:b1-09-pangenome (section 6). The genes of 20 genomes of E. coli, one square for 50 genes (Touchon and others 2009)."""

from _b1_09 import GREY, lead, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.3
Q = 0.142
CORE, SOME, ONE = 1976, 6808, 9054
MEAN = 4721


@figure("b1-09-pangenome", size=(W, H), aspect="equal",
        alt="Two blocks of small squares, each square for 50 genes. The left block is one genome of average size: 94 squares, 40 dark for genes that all 20 genomes "
            "have, 45 with a line for genes of some genomes, and 9 white for genes of this genome only. The right block is all genes of the 20 genomes together: 357 squares. The same 40 are dark, 136 have a line for genes in 2 to 19 genomes, and "
            "181 are white for genes in one genome only.")
def pangenome(c):
    c.view(0, W, 0, H)
    top = H - 0.30

    def square(x0, k, n, kind):
        i, j = divmod(k, n)
        x, y = x0 + i * Q, top - (j + 1) * Q
        s = Q - 0.024
        c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill={"core": "ink", "some": tint("accent", 0.55), "one": "white"}[kind], color="ink", width=0.5)
        if kind == "some":
            c.segment((x, y), (x + s, y + s), color="ink", width=0.5)

    n = 17
    core, some, one = round(CORE / 50), round(SOME / 50), round(ONE / 50)
    assert (core, some, one, round(MEAN / 50)) == (40, 136, 181, 94) and CORE + SOME + ONE == 17838
    own = round(ONE / 20 / 50)      # the share of one genome in the genes that only one genome has
    assert own == 9
    x0 = 0.30
    for k in range(94):
        square(x0, k, n, "core" if k < core else "some" if k < 94 - own else "one")
    say(c, x0 + 3 * Q, H - 0.14, "one genome")
    x1 = 2.02
    for k in range(core + some + one):
        square(x1, k, n, "core" if k < core else "some" if k < core + some else "one")
    say(c, x1 + 10.5 * Q, H - 0.14, "all genes of 20 genomes")
    y = top - n * Q - 0.18
    say(c, x0 + 3 * Q, y, "4,721 genes")
    say(c, x1 + 10.5 * Q, y, "17,838 genes")
    for x, kind, words in ((0.30, "core", "in all 20 genomes"), (2.02, "some", "in 2 to 19"), (3.62, "one", "in one only")):
        s = Q - 0.024
        c.polygon([(x, 0.07), (x + s, 0.07), (x + s, 0.07 + s), (x, 0.07 + s)], fill={"core": "ink", "some": tint("accent", 0.55), "one": "white"}[kind], color="ink", width=0.5)
        if kind == "some":
            c.segment((x, 0.07), (x + s, 0.07 + s), color="ink", width=0.5)
        say(c, x + 0.17, 0.13, words, pos="right")
