"""M1, Chapter 16, fig:m1-16-gene-rows (section 3). The two rows of human globin genes, to scale, from data/M1/globins/extract/genes.csv."""

from _m1_16 import GLOBINS, gene, head, inch, lead, rows, say, w
from bhb.figlib import figure, tint
from bhb.figlib.tikz import MAIN

W, H = w(1), 2.62
X0, S = 0.12, (w(1) - 0.24) / 44.6          # inches for a thousand letters
UP, LOW = 1.86, 0.52
NAMES = {"HBZ": "zeta", "HBM": "mu", "HBA2": "alpha 2", "HBA1": "alpha 1", "HBQ1": "theta", "HBE1": "epsilon", "HBG2": "gamma 2", "HBG1": "gamma 1", "HBD": "delta", "HBB": "beta"}
SHIFT = {"HBA2": -0.10, "HBA1": 0.04, "HBQ1": 0.18, "HBM": -0.02, "HBG2": -0.08, "HBG1": 0.12, "HBE1": 0.12, "HBB": -0.03, "HBZ": 0.02}


def used(c, x0, x1, y, words, x=None):
    """A bracket under a row, with the time of use."""
    c.path([(x0, y + 0.06), (x0, y), (x1, y), (x1, y + 0.06)], color="ink", width=0.8, layer=MAIN)
    say(c, (x0 + x1) / 2 if x is None else x, y - 0.13, words)


@figure("m1-16-gene-rows", size=(W, H), aspect="equal",
        alt="Two horizontal lines with a common scale in thousands of letters. Upper line, chromosome 16: zeta, a silent copy, mu, a silent copy, alpha 2, alpha 1 and theta. "
            "Lower line, chromosome 11: epsilon, gamma 2, gamma 1, a silent copy, delta and beta. Working genes are filled boxes and silent copies are open boxes. Brackets "
            "under the lines give the time of use: embryo for zeta and epsilon, before birth for the two gammas, before and after birth for alpha 2 and alpha 1, after birth "
            "for delta and beta.")
def gene_rows(c):
    inch(c, W, H)
    table = rows("genes.csv", GLOBINS)
    at = {}
    for number, y, tone in (("16", UP, "series1"), ("11", LOW, "series2")):
        g = [r for r in table if r["chromosome"] == number]
        lo, hi = min(int(r["start"]) for r in g), max(int(r["end"]) for r in g)
        assert hi - lo + 1 == {"16": 28536, "11": 44482}[number]
        c.path([(X0 - 0.08, y), (X0 + S * (hi - lo) / 1000 + 0.10, y)], color="ink", width=1.3)
        for r in g:
            a, b = int(r["start"]), int(r["end"])
            u = (a - lo if r["strand"] == "+" else hi - b) / 1000 * S + X0
            v = u + S * (b - a) / 1000
            at[r["gene"]] = (u, v)
            silent = r["kind"] == "pseudogene"
            gene(c, u, y, v - u, "white" if silent else tint(tone, 0.35), high=0.20, width=1.0)
            if not silent:
                say(c, (u + v) / 2 + SHIFT.get(r["gene"], 0), y + 0.25, NAMES[r["gene"]])
    head(c, 0.02, UP + 0.60, "chromosome 16", pos="right")
    head(c, 0.02, LOW + 0.60, "chromosome 11", pos="right")
    used(c, at["HBZ"][0], at["HBZ"][1], UP - 0.24, "embryo", x=0.30)
    used(c, at["HBA2"][0], at["HBA1"][1], UP - 0.24, "before and after birth")
    used(c, at["HBE1"][0], at["HBE1"][1], LOW - 0.24, "embryo", x=0.30)
    used(c, at["HBG2"][0], at["HBG1"][1], LOW - 0.24, "before birth")
    used(c, at["HBD"][0], at["HBB"][1], LOW - 0.24, "after birth")
    # the scale
    x1 = W - 0.12
    lead(c, (x1 - 10 * S, UP + 0.02), (x1, UP + 0.02), width=1.4)
    for x in (x1, x1 - 10 * S):
        lead(c, (x, UP - 0.03), (x, UP + 0.07), width=1.0)
    say(c, x1, UP - 0.16, "10,000 letters", pos="left", gap=0)
    for k, tone in enumerate(("series1", "series2")):
        gene(c, x1 - 1.30 + 0.19 * k, UP + 0.60, 0.16, tint(tone, 0.35), high=0.16)
    say(c, x1 - 0.88, UP + 0.60, "gene", pos="right", gap=0)
    gene(c, x1 - 1.11, UP + 0.36, 0.16, "white", high=0.16)
    say(c, x1 - 0.88, UP + 0.36, "silent copy", pos="right", gap=0)
