"""G2, Chapter 14, fig:g2-14-line-strip (section 4). How L1 copies itself into a new place, with the cut target as the primer."""

import numpy as np

from _g2_14 import CELL, ELEM, STRAND, bar, enzyme, head, inch, letters, rna, say, w, wave
from bhb.figlib import figure

W, H = w(1), 3.00
PANELS = 4
PW = W / 4
S = 0.105


@figure("g2-14-line-strip", size=(W, H), aspect="equal",
        alt="Four panels. 1, message: an element in the chromosome, an orange RNA with a tail of A, and two plum proteins on it. 2, nick: a double strand with 5'-TTAAAA-3' above and 3'-AATTTT-5' below; "
            "the lower strand is cut between the A and the first T. 3, copy: the A tail of the RNA is paired with the four T, and a new blue strand grows to the left along the RNA. 4, close: a new "
            "element with two strands in the chromosome, with a dashed part at its front end that is missing, and the same short stretch at both sides.")
def strip(c):
    inch(c, W, H)
    for k, name in enumerate(("1  message", "2  nick", "3  copy", "4  close")):
        head(c, PW * (k + 0.5), H - 0.12, name)
        if k:
            c.path([(PW * k, 0.05), (PW * k, H - 0.05)], color="light", width=0.6)
    # 1
    x = PW * 0.5
    bar(c, x - 0.60, x + 0.60, 0.92, 0.15)
    bar(c, x - 0.38, x + 0.38, 0.92, 0.15, fill=ELEM)
    c.arrow((x, 1.06), (x, 1.40), color="ink", width=1.3)
    rna(c, wave(x - 0.55, x + 0.16, 1.88, 0.035, 0.18), 2.4)
    letters(c, x + 0.265, 1.88, "AAAA", 0.10, "rna")
    enzyme(c, x - 0.02, 1.88, 0.18, 0.16)
    enzyme(c, x - 0.35, 1.90, 0.11, 0.10)
    say(c, x - 0.54, 1.63, "5'")
    say(c, x + 0.56, 1.63, "3'")
    say(c, x, 2.30, "RNA and proteins")
    say(c, x, 0.70, "L1")
    # 2
    x = PW * 1.5
    up, lo = 1.86, 1.50
    a = x - 2.5 * S
    c.path([(x - 0.60, up), (x + 0.60, up)], color=STRAND, width=2.2)
    cut = a + 1.5 * S
    c.path([(x - 0.60, lo), (cut - 0.03, lo)], color=STRAND, width=2.2)
    c.path([(cut + 0.03, lo), (x + 0.60, lo)], color=STRAND, width=2.2)
    letters(c, a, up - 0.09, "TTAAAA", S)
    letters(c, a, lo + 0.09, "AATTTT", S)
    for u, v, t in ((-0.52, up + 0.14, "5'"), (0.54, up + 0.14, "3'"), (-0.52, lo - 0.14, "3'"), (0.54, lo - 0.14, "5'")):
        say(c, x + u, v, t)
    c.arrow((cut, lo - 0.42), (cut, lo - 0.05), color="accent", width=1.6)
    say(c, cut + 0.06, lo - 0.54, "the enzyme cuts")
    say(c, x, 2.30, "the new place")
    # 3
    x = PW * 2.5
    top = 2.20
    t0 = x + 0.12                                   # the middle of the first T
    c.path([(x - 0.62, top), (x + 0.62, top)], color=STRAND, width=2.2)
    c.path([(x - 0.62, top - 0.20), (x - 0.38, top - 0.20)], color=STRAND, width=2.2)
    y = 1.56
    c.spline(np.array([(x + 0.62, top - 0.20), (x + 0.58, top - 0.30), (x + 0.57, y + 0.10), (x + 0.50, y), (t0 - S / 2 + 0.12, y), (t0 - S / 2, y)]), color=STRAND, width=2.2)
    letters(c, t0, y - 0.09, "TTTT", S)
    letters(c, t0, y - 0.27, "AAAA", S, "rna")
    c.path([(t0 - S / 2, y), (x - 0.26, y)], color="accent", width=2.6)
    rna(c, np.array([(t0 + 3.5 * S, y - 0.36), (x, y - 0.36), (x - 0.30, y - 0.36), (x - 0.48, y - 0.40), (x - 0.52, y - 0.56), (x - 0.38, y - 0.66), (x - 0.10, y - 0.62)]), 2.4)
    for u in np.arange(x - 0.10, t0 - S, 0.08):
        c.path([(u, y - 0.03), (u, y - 0.33)], color="muted", width=0.6)
    enzyme(c, x - 0.26, y - 0.17, 0.13, 0.25)
    say(c, x + 0.02, y - 0.62, "5'")
    say(c, x + 0.55, y - 0.48, "3'")
    say(c, x - 0.16, y + 0.17, "new DNA", color="accent")
    # 4
    x = PW * 3.5
    y = 1.56
    bar(c, x - 0.62, x + 0.62, y, 0.18)
    bar(c, x - 0.06, x + 0.44, y, 0.18, fill=ELEM)
    for u in (-0.16, 0.44):
        bar(c, x + u, x + u + 0.10, y, 0.18, fill="accent", color="accent")
    c.path([(x - 0.06, y + 0.16), (x - 0.06, y + 0.40)], color="muted", width=0.6)
    c.path([(x - 0.56, y + 0.31), (x - 0.06, y + 0.31), (x - 0.06, y + 0.49), (x - 0.56, y + 0.49)], closed=True, color="dna", width=1.0, dash="densely dashed")
    c.path([(x - 0.06, y + 0.31), (x + 0.44, y + 0.31), (x + 0.44, y + 0.49), (x - 0.06, y + 0.49)], closed=True, fill=ELEM, color="dna", width=1.0)
    say(c, x - 0.30, y + 0.66, "missing")
    for u in (-0.11, 0.49):
        c.path([(x + u, y - 0.12), (x + 0.19, y - 0.34)], color="ink", width=0.5)
    say(c, x + 0.12, y - 0.45, "the same letters")
    for k, (a, b) in enumerate((("the RNA meets", "its own proteins"), ("one strand is cut:", "a 3' end is free"), ("the target is", "the primer"), ("the front end", "is often missing"))):
        say(c, PW * (k + 0.5), 0.33, a)
        say(c, PW * (k + 0.5), 0.12, b)
