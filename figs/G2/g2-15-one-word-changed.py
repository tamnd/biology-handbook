"""G2, Chapter 15, fig:g2-15-one-word-changed (section 2). One place against all places with a codon."""

from _g2_15 import PROT, chain, dna, head, inch, rows, say, snake, trna, w
from bhb.figlib import figure

W, H = w(1), 2.90
LEUCINES = [int(r["number"]) for r in rows("beta-globin", "codons.csv") if r["codon"] == "CTG"]


@figure("g2-15-one-word-changed", size=(W, H), aspect="equal",
        alt="Two rows, each with the chain of beta-globin drawn as a winding string of 147 beads. Upper row, a change in one gene: one bead is marked, place 7. Lower row, a change in one transfer RNA: "
            "fifteen beads are marked, at the places 4, 15, 29, 32, 33, 49, 76, 79, 89, 92, 97, 107, 111, 115 and 142. Beside each row stands a small picture: a gene with one changed letter, and a "
            "transfer RNA with another amino acid at its upper end.")
def places(c):
    inch(c, W, H)
    assert LEUCINES == [4, 15, 29, 32, 33, 49, 76, 79, 89, 92, 97, 107, 111, 115, 142]
    c.path([(0, H / 2), (W, H / 2)], color="light", width=0.7)
    for y0, name, marks in ((H - 0.12, "one gene is changed: one place", [7]), (H / 2 - 0.14, "one transfer RNA is changed: each CUG", LEUCINES)):
        head(c, 1.42, y0, name, "right")
        pts = snake(1.52, W - 0.12, y0 - 0.34, 147, 40, 0.23)
        chain(c, pts, marks, r=0.034)
        say(c, 1.42, pts[0][1], "1", "left")
        end = pts[-1]
        say(c, end[0] - 0.08, end[1], "147", "left")
    # the gene with one other letter
    y = H - 0.72
    dna(c, 0.12, 1.12, y)
    for k in range(9):
        x = 0.20 + 0.105 * k
        c.path([(x, y - 0.026), (x, y + 0.026)], color="dna", width=0.6)
    c.path([(0.53, y - 0.085), (0.70, y - 0.085), (0.70, y + 0.085), (0.53, y + 0.085)], closed=True, fill="accent", color="ink", width=0.8)
    say(c, 0.62, y - 0.24, "one letter")
    # the transfer RNA with another load
    y = 0.50
    trna(c, 0.38, y, h=0.74, wide=0.32, load="accent")
    say(c, 0.62, y - 0.24, "another load")
