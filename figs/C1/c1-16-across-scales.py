"""C1, Chapter 16, fig:across-scales. The one idea, read at six sizes: from a single gene switched on, up to two
mammals that run the same plan at different speeds. Schematic, not to scale."""

import numpy as np

from bhb.figlib import figure, tint

import _c1_16 as k

CODE = "C1"


def s_gene(c, x, y):
    k.strand(c, x - 0.7, x + 0.7, y + 0.1, w=0.9)
    k.gene_bar(c, x - 0.25, y + 0.35, 0.5, 0.18, state="on")


def s_cell(c, x, y):
    k.cell(c, (x, y), 0.5, kind=k.MATURE, seed=3)
    c.point((x + 0.2, y - 0.2), color=k.COMMIT, r=2.2)


def s_tissue(c, x, y):
    for dx, dy in ((-0.35, 0.3), (0.0, 0.35), (0.35, 0.3), (-0.2, -0.05), (0.2, -0.05)):
        k.cell(c, (x + dx, y + dy), 0.22, kind=k.MATURE, seed=10 + int(10 * dx), nucleus=False)
    c.circle((x, y - 0.45), 0.2, color=k.STEM, width=1.0, fill=tint(k.STEM, 0.6))
    c.text((x, y - 0.7), "niche", pos="below", color="muted")


def s_organ(c, x, y):
    out = k.blob((x, y), 0.6, 0.55, 20, wobble=0.12, n=30)
    c.path(out, color=k.INK, width=1.0, closed=True, fill="white")
    for col, dx, dy in ((k.MATURE, -0.22, 0.18), (k.COMMIT, 0.2, 0.2), (k.GENE, 0.0, -0.22)):
        c.circle((x + dx, y + dy), 0.16, color=col, width=0.0, fill=tint(col, 0.55))


def s_body(c, x, y):
    c.circle((x, y + 0.45), 0.18, color=k.INK, width=1.0)
    c.path(k.blob((x, y - 0.05), 0.3, 0.42, 21, wobble=0.05, n=24), color=k.INK, width=1.0, closed=True, fill="white")
    for i, col in enumerate((k.MATURE, k.COMMIT, k.STEM, k.GENE)):
        c.point((x - 0.12 + 0.08 * i, y - 0.05), color=col, r=1.8)


def s_two(c, x, y):
    for cx, s in ((x - 0.3, 0.7), (x + 0.35, 1.0)):
        c.path(k.blob((cx, y), 0.28 * s, 0.2 * s, 22 + int(10 * cx), wobble=0.08, n=20),
               color=k.INK, width=1.0, closed=True, fill="white")
    c.text((x, y - 0.45), "mouse, human", pos="below", color="muted")


STOPS = ((s_gene, "a gene on"), (s_cell, "a cell"), (s_tissue, "a tissue"),
         (s_organ, "an organ"), (s_body, "a body"), (s_two, "same plan"))


@figure("c1-16-across-scales", size=(5.2, 2.6),
        alt="Six stops in a row, joined by arrows. First, a single gene switched on along a strand of DNA. Second, "
            "one cell that has built one tool. Third, a tissue of one kind of cell fed by a stem cell in its niche. "
            "Fourth, an organ made of several tissues. Fifth, a whole body that keeps its cell families in balance. "
            "Sixth, a mouse and a human, the same plan run at different speeds. Not to scale.")
def across_scales(c):
    xs = np.arange(6) * 2.1
    y = 0.0
    for i, (draw, lab) in enumerate(zip([s for s, _ in STOPS], [t for _, t in STOPS], strict=True)):
        draw(c, xs[i], y)
        c.text((xs[i], -1.15), lab, pos="below")
        if i < 5:
            c.arrow((xs[i] + 0.8, y), (xs[i] + 1.3, y), color="muted", width=0.9)
    c.text((xs[-1], 1.3), "not to scale", pos="above", color="muted")
