"""C1, Chapter 16, fig:gene-switch. The mechanism strip of mech:gene-switch in Section 2: a gene switched on and off,
step by step. Schematic, not to scale. Five panels, one for each numbered step. The panels are narrow, so each carries
one short caption and tells the rest by its glyphs and the chapter colours (a lit gold gene, a grey off gene)."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape

from _c1_16 import GENE, LIT, MATURE, OFF, cell, gene, lead, pale, strand, w

CODE = "C1"

PANELS = 5          # one step of the picture for each step of the mechanism


@figure("c1-16-gene-switch", size=(w(0.95), 2.3), alt="Five panels. One: a stretch of DNA with a gene and a short switch beside it. Two: two proteins bind the "
            "switch, one gold for on and one grey for off, and the gene lights up. Three: a cell holds a set of these "
            "proteins, its on genes lit, which fix its kind. Four: the cell divides and both daughters keep the same "
            "settings. Five: a master protein flips many switches at once and the cell takes a new path.")
def gene_switch(c):
    inches(c, w(0.95), 2.3)
    xs = [0.46 + 0.99 * k for k in range(5)]
    for x, words in zip(xs, (r"1 a switch\\by a gene", r"2 proteins\\bind it", r"3 the set\\fixes the kind", r"4 both\\inherit it",
                             r"5 a master\\sets many"), strict=True):
        lines(c, (x, 2.0), words)
    for x in xs[:-1]:
        c.segment((x + 0.495, 0.05), (x + 0.495, 1.72), color="muted", width=0.4, dash="dotted")

    def site(x, y, state="plain", copy=False, s=1.0):
        strand(c, x - 0.38 * s, x + 0.42 * s, y)
        c.polygon([(x + a * s, y + b * s) for a, b in ((-0.3, -0.05), (-0.12, -0.05), (-0.12, 0.05), (-0.3, 0.05))], color="accent",
                  width=0.9, fill="white")
        gene(c, (x + 0.18 * s, y), 0.34 * s, 0.1 * s, state, copy=copy)
    # 1 the switch and its gene
    site(xs[0], 1.15)
    lead(c, (xs[0] - 0.21, 0.86), (xs[0] - 0.21, 1.09))
    lead(c, (xs[0] + 0.2, 0.86), (xs[0] + 0.2, 1.09))
    c.text((xs[0] - 0.21, 0.86), "switch", pos="below", color="accent")
    c.text((xs[0] + 0.24, 0.86), "gene", pos="below", color=GENE)
    # 2 one protein turns the gene on, another holds it off
    x = xs[1]
    site(x, 1.32, "on", copy=True)
    c.circle((x - 0.21, 1.42), 0.075, color=LIT, width=0.8, fill=pale(LIT, 0.5))
    c.text((x, 1.25), "on", pos="below")
    site(x, 0.62, "off")
    c.polygon([(x - 0.29, 0.65), (x - 0.13, 0.65), (x - 0.13, 0.79), (x - 0.29, 0.79)], color="ink", width=0.8, fill=tint(OFF, 0.5))
    c.text((x, 0.55), "off", pos="below")
    # 3 the set of genes that are on

    def settings(at, s=1.0):
        for i, st in enumerate(("on", "off", "on", "on", "off")):
            gene(c, (at[0] + 0.135 * s * (i - 2), at[1]), 0.105 * s, 0.075 * s, st, copy=st == "on" and s == 1)
    cell(c, (xs[2], 1.12), 0.43, MATURE, "kind", nucleus=False)
    settings((xs[2], 1.12))
    c.text((xs[2], 0.62), "a skin cell", pos="below")
    # 4 both daughters have the same settings
    x = xs[3]
    cell(c, (x, 1.44), 0.24, MATURE, "mother", nucleus=False)
    settings((x, 1.44), 0.55)
    for side in (-1, 1):
        cell(c, (x + 0.24 * side, 0.68), 0.22, MATURE, f"twin{side}", nucleus=False)
        settings((x + 0.24 * side, 0.68), 0.5)
        c.arrow((x + 0.1 * side, 1.16), (x + 0.2 * side, 0.94), width=1.0)
    c.text((x, 0.42), "same kind", pos="below")
    # 5 one protein sets many switches
    x = xs[4]
    c.polygon(shape.place(shape.blob(0.13, 0.11, 0.1, shape.rng("master")), (x - 0.28, 1.05)), color="accent", width=1.1,
              fill=tint("accent", 0.6))
    for y in (1.45, 1.05, 0.65):
        strand(c, x + 0.08, x + 0.42, y)
        gene(c, (x + 0.27, y), 0.2, 0.09, "on", copy=True)
        d = np.array([x + 0.06, y]) - (x - 0.28, 1.05)
        d /= np.hypot(*d)
        c.arrow((x - 0.28 + 0.15 * d[0], 1.05 + 0.15 * d[1]), (x + 0.05, y), color="accent", width=0.9)
    c.text((x, 0.42), "a new path", pos="below")
