"""G2, Chapter 14, fig:g2-14-spots-strip (section 1). A gene for colour, the same gene with Ds in it, and with Ac in the cell too."""

from _g2_14 import CREAM, ELEM, HOST, PURPLE, bar, head, inch, kernel, say, scatter, start, w
from bhb.figlib import figure

W, H = w(1), 2.95
PW = W / 3


def gene(c, x, y, ds=False, on=True):
    """The gene C as a bar 1.1 long. With Ds it is longer by the element."""
    c.path([(x - 0.80, y), (x + 0.80, y)], color="dna", width=1.4)
    if ds:
        bar(c, x - 0.60, x - 0.16, y, 0.20)
        bar(c, x + 0.20, x + 0.60, y, 0.20)
        bar(c, x - 0.16, x + 0.20, y, 0.26, fill=ELEM)
        c.text((x + 0.02, y), r"\strut\textbf{Ds}", pos="center", color="white")
        say(c, x - 0.38, y, r"\textit{C}")
    else:
        bar(c, x - 0.55, x + 0.55, y, 0.20)
        say(c, x, y, r"\textit{C}")
    start(c, x - 0.68, y, on=on)


@figure("g2-14-spots-strip", size=(W, H), aspect="equal",
        alt="Three columns. Above each stands a bar for the gene C, below it a kernel. 1: the gene is whole, with a full arrow at its start, and the kernel is purple. 2: a block marked Ds sits in the gene, "
            "the arrow is dashed, no Ac is present, and the kernel is pale. 3: the block Ds leaves the gene in single cells, with Ac present, the arrow is full, and the kernel is pale with purple spots.")
def strip(c):
    inch(c, W, H)
    y = 1.98
    for k, name in enumerate(("1  the gene is whole", "2  Ds, and no Ac", "3  Ds, and Ac")):
        x = PW * (k + 0.5)
        head(c, x, H - 0.12, name)
        if k:
            c.path([(PW * k, 0.05), (PW * k, H - 0.05)], color="light", width=0.6)
        gene(c, x, y, ds=k == 1, on=k != 1)
    x = PW * 2.5
    bar(c, x + 0.22, x + 0.58, y + 0.52, 0.26, fill=ELEM)
    c.text((x + 0.40, y + 0.52), r"\strut\textbf{Ds}", pos="center", color="white")
    c.arrow((x + 0.04, y + 0.16), (x + 0.20, y + 0.42), color="ink", width=1.2)
    for k, (fill, sp) in enumerate(((PURPLE, ()), (CREAM, ()), (CREAM, scatter(21, 13, 0.045)))):
        kernel(c, PW * (k + 0.5), 1.10, 1.02, fill=fill, spots=sp)
    for k, (a, b) in enumerate((("colour in all cells", ""), ("the gene is silent", "in all cells"), ("in a spot, Ds has", "left the gene"))):
        say(c, PW * (k + 0.5), 0.32, a)
        if b:
            say(c, PW * (k + 0.5), 0.12, b)
