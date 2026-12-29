"""M1, Chapter 1, fig:m1-01-same-chain (section 1). The first 24 residues of hair keratin, haemoglobin and amylase as beads with their letters."""

from _m1_01 import COLOUR, KIND, head, say, w, Inch
from bhb.figlib import figure

W, H = w(1), 2.75
ROWS = [("Hair keratin K31", "MPYNFCLPSLSCRTSCSSRPCVPP", "392~more"), ("Haemoglobin, beta chain", "VHLTPEEKSAVTALWGKVNVDEVG", "122~more"), ("Amylase of saliva", "QYSSNTQQGRTSIVHLFEWRWVDI", "472~more")]
R, D, X = 0.088, 0.1815, 0.34


@figure("m1-01-same-chain", size=(W, H), aspect="equal",
        alt="Three rows of 24 beads on a string, each row from the N end on the left to the C side on the right. Each bead has a letter. Hair keratin: M P Y N F C L P S L S "
            "C R T S C S S R P C V P P. Haemoglobin, beta chain: V H L T P E E K S A V T A L W G K V N V D E V G. Amylase: Q Y S S N T Q Q G R T S I V H L F E W R W V D I. "
            "A key gives four classes: oily, polar, positive with a plus sign and negative with a minus sign. After each row stands the number of residues still to come: "
            "392, 122 and 472.")
def same_chain(c):
    c.view(0, W, 0, H)
    p = Inch(c, 1.0)
    for k, (name, seq, more) in enumerate(ROWS):
        y = 2.28 - 0.72 * k
        head(p, X - R, y + 0.26, name, pos="right")
        say(p, 0.09, y, "N")
        x1 = X + 23 * D
        p.path([(X, y), (x1 + 0.17, y)], color="ink", width=1.0)
        for j, a in enumerate(seq):
            p.circle((X + j * D, y), R, fill=COLOUR[KIND[a]], color="ink", width=0.6)
            p.text((X + j * D, y), r"\textbf{" + a + "}", size="small")
        say(p, W - 0.02, y, more, pos="left")
    x = X - R
    for kind, sign, words, wide in (("oily", "", "oily", 0.75), ("polar", "", "polar", 0.80), ("plus", "+", "positive", 1.05), ("minus", "-", "negative", 1.0)):
        p.circle((x + R, 0.15), R, fill=COLOUR[kind], color="ink", width=0.6)
        if sign:
            p.path([(x + R - 0.05, 0.15), (x + R + 0.05, 0.15)], color="ink", width=1.1)
        if sign == "+":
            p.path([(x + R, 0.10), (x + R, 0.20)], color="ink", width=1.1)
        say(p, x + 2 * R + 0.05, 0.15, words, pos="right")
        x += wide + 0.25
