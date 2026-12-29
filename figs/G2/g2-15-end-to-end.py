"""G2, Chapter 15, fig:g2-15-end-to-end (section 6). The gene for beta-globin in six steps."""

import numpy as np

from _g2_15 import DNA1, DNA2, FAINT, GREY, chain, dna, head, inch, line, oval, ribosome, say, trna, twist, w
from bhb.figlib import figure, tint

W, H = w(1), 3.58
PANELS = 6
PW, PH = 1.72, 1.75
GAP = (W - 3 * PW) / 2
EXONS = ((0.40, 0.56), (0.70, 0.96), (1.36, 1.58))
EX = tint("rna", 0.35)


def block(c, x0, x1, y, h=0.10, fill=EX):
    c.path([(x0, y - h), (x1, y - h), (x1, y + h), (x0, y + h)], closed=True, fill=fill, color="ink", width=0.8)


@figure("g2-15-end-to-end", size=(W, H), aspect="equal",
        alt="Six panels in two rows. 1, gene: a double strand of DNA with three filled boxes and two gaps, and a small box marked CATAAAA before them. 2, copy: a plum-coloured polymerase on the DNA with a "
            "strand of RNA leaving it. 3, trim: three boxes of RNA joined, with a cap in front, a tail behind, and two loops thrown out. 4, read: a ribosome on the message with a growing chain. 5, fold: "
            "four rounded chains, two of them shaded for beta, each with a small haem. 6, hand on: a DNA double strand that parts into two, each with a new strand.")
def six(c):
    inch(c, W, H)
    at = []
    for k, name in enumerate(("1  gene", "2  copy", "3  trim", "4  read", "5  fold", "6  hand on")):
        x, y = (k % 3) * (PW + GAP), H - PH - (k // 3) * (H - PH)
        c.rounded_rect(x + 0.01, y + 0.01, x + PW - 0.01, y + PH - 0.01, 0.05, fill=FAINT, color=GREY, width=0.7)
        head(c, x + PW / 2, y + PH - 0.15, name)
        at.append((x, y))
    # 1 the gene
    x, y = at[0]
    m = y + 0.86
    dna(c, x + 0.05, x + PW - 0.05, m)
    for a, b in EXONS:
        block(c, x + a, x + b, m, 0.11, tint("dna", 0.45))
    block(c, x + 0.20, x + 0.27, m, 0.08, "white")
    c.path([(x + 0.235, m + 0.10), (x + 0.235, m + 0.24)], color="ink", width=0.5)
    say(c, x + 0.08, m + 0.36, "CATAAAA", "right")
    say(c, x + 0.48, m - 0.24, "1")
    say(c, x + 0.83, m - 0.24, "2")
    say(c, x + 1.47, m - 0.24, "3")
    say(c, x + PW / 2, y + 0.22, "1,608 bases")
    # 2 the polymerase
    x, y = at[1]
    m = y + 0.84
    c.path(oval(x + 0.98, m + 0.02, 0.42, 0.30, 60, power=2.6), closed=True, fill=tint("protein", 0.62), color="protein", width=1.0)
    for s, col in ((1, DNA1), (-1, DNA2)):
        line(c, (x + 0.06, m + 0.027 * s), (x + 0.56, m + 0.027 * s), (x + 0.76, m + 0.11 * s), (x + 1.02, m + 0.11 * s), (x + 1.22, m + 0.027 * s), (x + PW - 0.06, m + 0.027 * s), color=col, width=1.6)
    line(c, (x + 1.04, m - 0.055), (x + 0.80, m - 0.055), (x + 0.62, m + 0.16), (x + 0.46, m + 0.40), (x + 0.20, m + 0.46), color="rna", width=2.0)
    say(c, x + 0.12, m + 0.40, "$5'$")
    c.arrow((x + 1.12, m - 0.42), (x + 1.52, m - 0.42), color="ink", width=1.2)
    say(c, x + PW / 2, y + 0.22, "RNA polymerase II")
    # 3 the message and the two loops
    x, y = at[2]
    m = y + 0.66
    c.path([(x + 0.16, m), (x + 1.60, m)], color="rna", width=1.6)
    for a, b in ((0.26, 0.42), (0.42, 0.74), (0.74, 1.02)):
        block(c, x + a, x + b, m)
    c.circle((x + 0.17, m), 0.07, n=24, fill="ink", color=None)
    say(c, x + 1.32, m + 0.12, "AAAA")
    line(c, (x + 0.40, m + 0.34), (x + 0.30, m + 0.52), (x + 0.42, m + 0.66), (x + 0.55, m + 0.52), (x + 0.45, m + 0.34), color="rna", width=1.3)
    line(c, (x + 0.90, m + 0.34), (x + 0.72, m + 0.56), (x + 0.86, m + 0.74), (x + 1.10, m + 0.76), (x + 1.26, m + 0.58), (x + 1.12, m + 0.40), (x + 0.96, m + 0.33), color="rna", width=1.3)
    c.arrow((x + 0.425, m + 0.13), (x + 0.425, m + 0.28), color="ink", width=0.8)
    c.arrow((x + 0.74, m + 0.13), (x + 0.86, m + 0.30), color="ink", width=0.8)
    say(c, x + PW / 2, y + 0.22, "628 letters and a tail")
    # 4 the ribosome
    x, y = at[3]
    m = y + 0.62
    ribosome(c, x + 0.84, m, 1.0)
    line(c, (x + 0.06, m), (x + 0.60, m), (x + 1.20, m), (x + PW - 0.06, m), color="rna", width=2.0)
    trna(c, x + 0.92, m + 0.10, h=0.32, wide=0.09, width=2.4)
    beads = np.array([(1.10, 0.52), (1.05, 0.62), (0.97, 0.70), (0.86, 0.72), (0.75, 0.70), (0.64, 0.73), (0.54, 0.79), (0.42, 0.80), (0.31, 0.75), (0.21, 0.70)]) + (x + 0.0, m - 0.13)
    chain(c, beads, [], r=0.052)
    say(c, x + 0.30, m - 0.15, "AUG")
    say(c, x + 1.42, m - 0.15, "UAA")
    say(c, x + PW / 2, y + 0.22, "147 codons")
    # 5 four chains, each with a haem
    x, y = at[4]
    for a, b, beta in ((0.62, 1.12, False), (1.10, 1.12, True), (0.62, 0.68, True), (1.10, 0.68, False)):
        c.path(oval(x + a, y + b, 0.27, 0.235, 50, angle=20 if (a < 0.8) == (b > 0.9) else -20, power=2.4), closed=True, fill=tint("protein", 0.45 if beta else 0.84), color="protein", width=1.0)
        c.path([(x + a - 0.05, y + b + 0.10), (x + a + 0.05, y + b + 0.10), (x + a + 0.05, y + b + 0.17), (x + a - 0.05, y + b + 0.17)], closed=True, fill="energy", color="ink", width=0.6)
        say(c, x + a, y + b - 0.04, r"$\beta$" if beta else r"$\alpha$")
    say(c, x + PW / 2, y + 0.22, r"each $\beta$: 146 residues")
    # 6 copied and handed on
    x, y = at[5]
    twist(c, [(x + 0.86, y + 0.40), (x + 0.86, y + 0.62), (x + 0.86, y + 0.86)])
    twist(c, [(x + 0.84, y + 0.86), (x + 0.74, y + 1.02), (x + 0.56, y + 1.16), (x + 0.44, y + 1.42)], new=True)
    twist(c, [(x + 0.88, y + 0.86), (x + 0.98, y + 1.02), (x + 1.16, y + 1.16), (x + 1.28, y + 1.42)], new=True)
    say(c, x + PW / 2, y + 0.22, "new strands: red")
