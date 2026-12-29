"""G2, Chapter 15, fig:g2-15-chapter-map (index.md). The way through the six sections."""

from _g2_15 import BASE, FAINT, GREY, chain, head, inch, line, oval, ribosome, say, snake, w
from bhb.figlib import figure, tint

W, H = w(1), 2.70
BW, BH = 1.60, 1.16
XS = [0.02, (W - BW) / 2, W - BW - 0.02]
Y1, Y2 = H - BH - 0.02, 0.02


def box(c, x, y, name):
    c.rounded_rect(x, y, x + BW, y + BH, 0.06, fill=FAINT, color=GREY, width=0.8)
    head(c, x + BW / 2, y + BH - 0.15, name)


@figure("g2-15-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in two rows. Upper row, from left to right with arrows: 1 one code, with a codon and its amino acid; 2 hard to change, with a chain in which many beads are marked; "
            "3 an RNA to compare, with a ribosome. An arrow goes down from box 3 to the lower row, which runs from right to left: 4 three branches, with a tree; 5 the shared cell, with a cell and lines "
            "behind it; 6 one gene, with three boxes joined by lines.")
def way(c):
    inch(c, W, H)
    for x, y, name in ((XS[0], Y1, "1  one code"), (XS[1], Y1, "2  hard to change"), (XS[2], Y1, "3  an RNA to compare"),
                       (XS[2], Y2, "4  three branches"), (XS[1], Y2, "5  the shared cell"), (XS[0], Y2, "6  one gene")):
        box(c, x, y, name)
    for k in (0, 1):
        c.arrow((XS[k] + BW + 0.02, Y1 + BH / 2), (XS[k + 1] - 0.02, Y1 + BH / 2), color="ink", width=1.5)
        c.arrow((XS[k + 1] - 0.02, Y2 + BH / 2), (XS[k] + BW + 0.02, Y2 + BH / 2), color="ink", width=1.5)
    c.arrow((XS[2] + BW / 2, Y1 - 0.02), (XS[2] + BW / 2, Y2 + BH + 0.02), color="ink", width=1.5)
    # 1
    x, y = XS[0], Y1 + 0.46
    for k, b in enumerate("CUG"):
        a = x + 0.16 + 0.22 * k
        c.path([(a, y - 0.13), (a + 0.20, y - 0.13), (a + 0.20, y + 0.13), (a, y + 0.13)], closed=True, fill=BASE[b], color="ink", width=0.7)
        say(c, a + 0.10, y, b)
    c.arrow((x + 0.86, y), (x + 1.08, y), color="ink", width=1.2)
    c.circle((x + 1.30, y), 0.17, n=40, fill=tint("protein", 0.72), color="protein", width=0.9)
    say(c, x + 1.30, y, "Leu")
    # 2
    chain(c, snake(XS[1] + 0.20, XS[1] + BW - 0.20, Y1 + 0.70, 38, 13, 0.21), [3, 9, 12, 16, 22, 25, 30, 37], r=0.036, big=0.056, fill="series3")
    # 3
    x, y = XS[2] + BW / 2, Y1 + 0.36
    ribosome(c, x, y, 0.95)
    line(c, (x - 0.66, y), (x, y), (x + 0.66, y), color="rna", width=2.0)
    # 4
    x, y = XS[2] + 0.30, Y2 + 0.44
    for (dy, col) in ((0.32, "series1"), (0.0, "series4"), (-0.32, "series2")):
        if dy < 0:
            c.path([(x, y), (x, y + dy), (x + 1.0, y + dy)], color=col, width=2.0)
        else:
            c.path([(x + 0.26, y + 0.16), (x + 0.26, y + dy), (x + 1.0, y + dy)], color=col, width=2.0)
    c.path([(x - 0.14, y), (x, y), (x, y + 0.16), (x + 0.26, y + 0.16)], color="ink", width=2.0)
    # 5
    x, y = XS[1] + BW / 2, Y2 + 0.36
    for q in (-0.62, -0.44, 0.40, 0.58):
        line(c, (x + q * 0.35, y - 0.26), (x + q * 0.7, y - 0.02), (x + q, y + 0.24), color="muted", width=0.8)
    line(c, (x, y - 0.30), (x, y), color="ink", width=1.8)
    line(c, (x, y), (x - 0.05, y + 0.26), (x - 0.22, y + 0.46), color="series2", width=1.8)
    line(c, (x, y), (x + 0.05, y + 0.26), (x + 0.22, y + 0.46), color="series4", width=1.8)
    c.path(oval(x, y, 0.21, 0.14, 40), closed=True, fill=tint("wall", 0.62), color="ink", width=1.3)
    # 6
    x, y = XS[0] + 0.14, Y2 + 0.46
    c.path([(x, y), (x + 1.32, y)], color="dna", width=1.2)
    for a, b in ((0.08, 0.22), (0.38, 0.72), (1.02, 1.24)):
        c.path([(x + a, y - 0.10), (x + b, y - 0.10), (x + b, y + 0.10), (x + a, y + 0.10)], closed=True, fill=tint("dna", 0.55), color="ink", width=0.8)
