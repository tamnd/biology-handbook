"""E1, Chapter 3, fig:e1-03-fusion-strip. The fusion that made human chromosome 2, in four steps, and the DNA letters at the
joint. Schematic; the letters are those of the human assembly hs1 (nurk2022) at the joint in 2q13, read in the UCSC browser."""

import math

from _e1_03 import w
from bhb.figlib import figure, tint

PANELS = 4           # one panel for each step of mech:e1-03-fusion
W, H = w(1), 3.55
A, B, CAP = "series1", "series5", "series2"
R = 0.085


def bar(c, x0, x1, y, color, r=R):
    c.polygon([(x0, y - r), (x1, y - r), (x1, y + r), (x0, y + r)], fill=tint(color, 0.55), color=color, width=0.8)


def cap(c, x, y, side, r=R):
    """The telomere at x: side -1 for a left tip, 1 for a right tip."""
    n = 0.10
    pts = [(x, y - r), (x, y + r), (x + side * (n - 0.03), y + r), (x + side * n, y + 0.4 * r), (x + side * n, y - 0.4 * r),
           (x + side * (n - 0.03), y - r)]
    c.polygon(pts, fill=tint(CAP, 0.35), color=CAP, width=0.8)


def cen(c, x, y, live=True, r=R):
    if live:
        c.circle((x, y), 0.105, color="ink", width=0.9, fill="ink")
    else:
        c.circle((x, y), 0.075, color="muted", width=0.9, fill="white")


@figure("e1-03-fusion-strip", size=(W, H), aspect="equal",
        alt="Four rows. Row 1: two separate chromosomes, blue and red, each with an orange telomere at both ends and one black "
            "centromere, and two arrows that show that they move together. Row 2: the two short arms meet with their telomeres. Row 3: one long chromosome, with two orange "
            "telomeres side by side at the joint and two centromeres. Row 4: the same chromosome, with one black working "
            "centromere and one white silent centromere. Below, the DNA letters at the joint: repeats of GGGTTA on the "
            "left side turn into repeats of CCCTAA on the right side.")
def fusion_strip(c):
    c.view(0, W, 0, H)
    x0 = 0.30
    la, sa = 1.50, 0.42          # long and short arm of 2A
    lb, sb = 1.70, 0.46
    rows = [3.40, 2.78, 2.16, 1.54]
    words = ["two chromosomes, four telomeres", "the ends of the short arms join", "one chromosome, two centromeres",
             "one centromere is silent"]
    for k, (y, t) in enumerate(zip(rows, words)):
        gap = (0.40, 0.0, 0.0, 0.0)[k]
        yb = y - 0.30
        c.text((0.02, yb), rf"\textbf{{{k + 1}}}", pos="right")
        c.text((x0 - 0.02, yb + 0.23), t, pos="right")
        a1 = x0 + 0.10 + la + sa
        b0 = a1 + 0.20 + gap
        cap(c, x0 + 0.10, yb, -1)
        bar(c, x0 + 0.10, a1, yb, A)
        cap(c, a1, yb, 1)
        cap(c, b0, yb, -1)
        bar(c, b0, b0 + sb + lb, yb, B)
        cap(c, b0 + sb + lb, yb, 1)
        cen(c, x0 + 0.10 + la, yb)
        cen(c, b0 + sb, yb, live=k < 3)
        if k == 0:
            c.arrow((a1 - 0.40, yb - 0.18), (a1 + 0.12, yb - 0.18), color="ink", width=1.0)
            c.arrow((b0 + 0.40, yb - 0.18), (b0 - 0.12, yb - 0.18), color="ink", width=1.0)
    a1 = x0 + 0.10 + la + sa + 0.10
    y = 0.62
    c.segment((a1 - 0.10, 1.54 - 0.30 - 0.10), (0.30, y + 0.15), color="muted", width=0.7)
    c.segment((a1 + 0.10, 1.54 - 0.30 - 0.10), (W - 0.30, y + 0.15), color="muted", width=0.7)
    seq = "GGGTTGGGGTTAGGGTTAGCTAAACCTAACCCTAACCCC"
    mid = seq.index("AGCTAA") + 2
    n = len(seq)
    step = (W - 0.36) / n
    for i, ch in enumerate(seq):
        x = 0.18 + step * (i + 0.5)
        c.polygon([(x - step / 2, y - 0.11), (x + step / 2, y - 0.11), (x + step / 2, y + 0.11), (x - step / 2, y + 0.11)],
                  fill=tint(A if i < mid else B, 0.75), color=None, width=0)
        c.text((x, y), ch, pos="center")
    c.text((0.18, 0.34), "repeats of TTAGGG", pos="right")
    c.text((W - 0.18, 0.34), "repeats of CCCTAA", pos="left")
