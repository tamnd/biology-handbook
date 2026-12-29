"""M1, Chapter 1, fig:m1-01-copies (section 6). Copies of one protein in one cell, on a scale of tens."""

from _m1_01 import math, say, tint, w
from bhb.figlib import figure

W, H = w(1), 2.75
BARS = [("one protein of baker's yeast", 50, 1e6, 2.95), ("one protein of a human cell line", 1, 2e7, 1.95)]


@figure("m1-01-copies", size=(W, H), aspect="auto",
        alt="A scale of copies per cell from 1 to one thousand million, each step ten times the one before. Two horizontal bars show ranges: proteins of baker's yeast from "
            "below 50 to above one million; proteins of a human cell line from about 1 to 20 million. A point shows haemoglobin in one red cell at 310 million. A second point, at "
            "3 million, marks all proteins of one E. coli cell together.")
def copies(c):
    c.view(-0.35, 9.45, -1.25, 3.75)
    for k in range(10):
        c.path([(k, 0), (k, 3.6)], color="light", width=0.5)
        c.tick((k, 0), (0, 1))
        c.text((k, -0.36), r"\strut " + (f"$10^{{{k}}}$" if k else "1"))
    c.path([(0, 0), (9.3, 0)], color="ink", width=0.8)
    for words, lo, hi, y in BARS:
        a, b = math.log10(lo), math.log10(hi)
        c.polygon([(a, y - 0.14), (b, y - 0.14), (b, y + 0.14), (a, y + 0.14)], fill=tint("protein", 0.45), color="protein", width=0.8)
        c.text(((a + b) / 2, y + 0.42), r"\strut " + words, halo=True)
    c.arrow((math.log10(50), 2.95), (math.log10(50) - 0.45, 2.95), color="protein", width=1.4)
    c.arrow((6, 2.95), (6.45, 2.95), color="protein", width=1.4)
    c.point((math.log10(3.1e8), 0.85), color="protein", r=3.2)
    c.point((math.log10(3e6), 0.85), color="protein", r=3.2, hollow=True)
    say(c, 9.42, 1.30, "haemoglobin in a red cell", pos="left", halo=True)
    say(c, math.log10(3e6) - 0.15, 0.85, r"all proteins of one \textit{E. coli}", pos="left", halo=True)
    say(c, 4.65, -0.95, "copies in one cell")
