"""G2, Chapter 15, fig:g2-15-aligned-stretch (section 3). One stretch of the small ribosomal RNA in eight kinds of ribosome."""

from _g2_15 import BASE, fasta, inch, say, w
from bhb.figlib import figure

W, H = w(1), 3.46
X0, CW, CH = 1.12, 0.1545, 0.178
KINDS = [(1, "yeast"), (3, "mouse"), (2, "duckweed"), (4, r"\textit{E. coli}"), (6, r"\textit{Bacillus}"), (9, "chloroplast"), (10, "methane, sludge"), (13, "methane, mud")]
LONG, CUT, FRAME = 44, 18, 19


def stretch(s):
    k = s.index("CACACCGCCCGUC") - 21
    return s[k:k + LONG]


@figure("g2-15-aligned-stretch", size=(W, H), aspect="equal",
        alt="Eight rows of 44 letters each, one below the other: yeast, mouse, duckweed, E. coli, a Bacillus, a chloroplast, a methane maker from sludge and one from mud. The rows are broken once, after 18 letters. "
            "Columns in which all eight letters agree are white, and the others are tinted by letter. A long run of agreement, ACACACCGCCCGUC, stands in the lower half. In the column before it the first six "
            "rows have U and the two methane makers have C, and a frame marks this column.")
def aligned(c):
    inch(c, W, H)
    seqs = fasta("small-subunit-rna", "sequences.fa")
    got = [(name, stretch(seqs[k - 1][1])) for k, name in KINDS]
    assert got[0][1] == "AUUACGUCCCUGCCCUUUGUACACACCGCCCGUCGCUAGUACCG" and got[7][1] == "AAUACGUCCCUGCUCCUUGCACACACCGCCCGUCAAACCACCCG"
    for half, (a, b) in enumerate(((0, CUT), (CUT, LONG))):
        top = H - 0.20 - half * (8 * CH + 0.36)
        for i, (name, s) in enumerate(got):
            y = top - (i + 0.5) * CH
            say(c, X0 - 0.08, y, name, "left")
            for k in range(a, b):
                x = X0 + (k - a) * CW
                same = len({q[k] for _, q in got}) == 1
                c.path([(x, y - CH / 2), (x + CW, y - CH / 2), (x + CW, y + CH / 2), (x, y + CH / 2)], closed=True, fill="white" if same else BASE[s[k]], color="light", width=0.4)
                c.text((x + CW / 2, y), r"\smash{" + s[k] + r"}\vphantom{H}")
        c.path([(X0, top), (X0 + (b - a) * CW, top), (X0 + (b - a) * CW, top - 8 * CH), (X0, top - 8 * CH)], closed=True, color="ink", width=0.7)
        if half == 0:
            say(c, X0 + CW / 2, top + 0.11, "$5'$")
            for k, words in enumerate(("white: all eight agree", "tint: they differ", "frame: U against C")):
                say(c, X0 + CUT * CW + 0.14, top - 0.28 - 0.24 * k, words, "right")
        else:
            say(c, X0 + (b - a - 0.5) * CW, top + 0.11, "$3'$")
            x = X0 + (FRAME - CUT) * CW
            c.path([(x, top + 0.02), (x + CW, top + 0.02), (x + CW, top - 8 * CH - 0.02), (x, top - 8 * CH - 0.02)], closed=True, color="ink", width=2.0)
