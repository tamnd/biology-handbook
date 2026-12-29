"""G2, Chapter 1, fig:g2-01-genomes-log (section 6). Nine genomes on a logarithmic scale."""

import math

from _g2_01 import inch, say, w
from bhb.figlib import figure

W, H = w(1), 3.20
DATA = [("tobacco mosaic virus", 6395, "rna", r"6.4 thousand"), ("SARS-CoV-2", 29903, "rna", "29.9 thousand"), ("phage T2", 163825, "dna", "164 thousand"),
        (r"\textit{E. coli}", 4639221, "dna", "4.6 million"), ("baker's yeast", 1.2068e7, "dna", "12 million"), ("rice", 3.89e8, "dna", "389 million"),
        ("strawberry", 8.13e8, "dna", "813 million"), ("human", 3.055e9, "dna", "3.06 thousand million"), ("fork fern", 1.6045e11, "dna", "160 thousand million")]


@figure("g2-01-genomes-log", size=(W, H), aspect="equal",
        alt="A chart with a logarithmic scale from one thousand to one million million nucleotides or base pairs. Nine points, from small to large: tobacco mosaic virus 6.4 "
            "thousand and SARS-CoV-2 29.9 thousand, both marked as RNA; phage T2 164 thousand, E. coli 4.6 million, baker's yeast 12 million, rice 389 million, strawberry 813 "
            "million, human 3.06 thousand million, fork fern 160 thousand million, all marked as DNA.")
def genomes(c):
    inch(c, W, H)
    x0, x1, y0, step = 1.52, W - 0.16, 0.50, 0.292
    top = y0 + step * 9 + 0.03

    def at(v):
        return x0 + (x1 - x0) * (math.log10(v) - 3) / 9

    for e in range(3, 13):
        c.path([(at(10 ** e), y0), (at(10 ** e), top)], color="light", width=0.4)
        c.path([(at(10 ** e), y0), (at(10 ** e), y0 - 0.05)], color="ink", width=0.5)
        if e % 3 == 0:
            c.label((at(10 ** e), y0 - 0.05), f"10^{{{e}}}", pos="below", size="footnotesize")
    c.path([(x0, y0), (x1, y0)], color="ink", width=0.7)
    say(c, (x0 + x1) / 2, 0.10, "nucleotides (RNA) or base pairs (DNA)")
    for k, (name, v, kind, words) in enumerate(DATA):
        y = top - 0.03 - step * (k + 0.5)
        x = at(v)
        c.path([(x0, y), (x - 0.07, y)], color=kind, width=0.9, dash="dotted")
        if kind == "rna":
            c.path([(x - 0.055, y - 0.055), (x + 0.055, y - 0.055), (x + 0.055, y + 0.055), (x - 0.055, y + 0.055)], closed=True, fill="rna", color="ink", width=0.5)
        else:
            c.circle((x, y), 0.062, fill="dna", color="ink", width=0.5)
        say(c, x0 - 0.08, y, name, "left")
        if k < 7:
            c.text((x + 0.12, y), r"\strut " + words, pos="right", halo=True)
        else:
            c.text((x - 0.12, y), r"\strut " + words, pos="left", halo=True)
    for y, kind, name in ((top - 0.30, "rna", "genes of RNA"), (top - 0.56, "dna", "genes of DNA")):
        x = 4.02
        if kind == "rna":
            c.path([(x - 0.055, y - 0.055), (x + 0.055, y - 0.055), (x + 0.055, y + 0.055), (x - 0.055, y + 0.055)], closed=True, fill="rna", color="ink", width=0.5)
        else:
            c.circle((x, y), 0.062, fill="dna", color="ink", width=0.5)
        c.text((x + 0.10, y), r"\strut " + name, pos="right", halo=True)
