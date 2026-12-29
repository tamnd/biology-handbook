"""M1, Chapter 5, fig:m1-05-domain-maps (section 3). Three human proteins as rows of domains, to one scale, after UniProt."""

from _m1_05 import head, inch, say, w
from bhb.figlib import figure, tint
from bhb.figlib.tikz import MAIN

W, H = w(1), 2.90
X0, K = 0.72, 4.12 / 536
ROWS = [("SRC", 536, [("SH3", 84, 145), ("SH2", 151, 248), ("kinase", 270, 523)]),
        ("GRB2", 217, [("SH3", 1, 58), ("SH2", 60, 152), ("SH3", 156, 215)]),
        ("NCK1", 377, [("SH3", 2, 61), ("SH3", 106, 165), ("SH3", 190, 252), ("SH2", 282, 376)])]
COLOUR = {"SH3": "series1", "SH2": "series2", "kinase": "series3"}


def domain(c, name, a, b, y):
    h = {"SH3": 0.235, "SH2": 0.19, "kinase": 0.19}[name]
    fill = tint(COLOUR[name], 0.72)
    if name == "SH3":
        c.circle(((a + b) / 2, y), h, fill=fill, color=COLOUR[name], width=1.2, layer=MAIN)
    else:
        c.rounded_rect(a, y - h, b, y + h, 0.08 if name == "SH2" else 0.19, fill=fill, color=COLOUR[name], width=1.2)
    say(c, (a + b) / 2, y, name)


@figure("m1-05-domain-maps", size=(W, H), aspect="equal",
        alt="Three horizontal bars drawn to one scale, from residue 1 to 536. SRC has 536 residues: a loose start, then an SH3 domain as a small circle, an SH2 "
            "domain as a rounded box and a long kinase domain. GRB2 has 217 residues: SH3, SH2, SH3. NCK1 has 377 residues: SH3, SH3, SH3, SH2. A key says that "
            "SH3 holds a stretch with many prolines, SH2 holds a tyrosine with a phosphate, and the kinase moves a phosphate.")
def maps(c):
    inch(c, W, H)
    for (name, n, parts), y in zip(ROWS, (2.60, 2.00, 1.40), strict=True):
        head(c, 0.04, y, name, pos="right")
        c.path([(X0, y), (X0 + K * n, y)], color="ink", width=1.6)
        for d, a, b in parts:
            domain(c, d, X0 + K * a, X0 + K * b, y)
        c.label((X0 + K * n + 0.06, y), str(n), pos="right", gap=1)
    c.path([(0.04, 1.03), (W - 0.04, 1.03)], color="light", width=0.6)
    for d, y, words in (("SH3", 0.80, "holds a stretch with many prolines"), ("SH2", 0.48, "holds a tyrosine that carries a phosphate"),
                        ("kinase", 0.16, "moves a phosphate from ATP to a protein")):
        fill = tint(COLOUR[d], 0.72)
        if d == "SH3":
            c.circle((0.24, y), 0.10, fill=fill, color=COLOUR[d], width=1.0)
        else:
            c.rounded_rect(0.08, y - 0.08, 0.40, y + 0.08, 0.04 if d == "SH2" else 0.08, fill=fill, color=COLOUR[d], width=1.0)
        say(c, 0.52, y, d, pos="right")
        say(c, 1.12, y, words, pos="right")
