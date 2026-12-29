"""G2, Chapter 14, fig:g2-14-cut-and-paste (section 2). The cut and paste movement in four steps. Target: the Wx gene of maize."""

from _g2_14 import ELEM, STRAND, enzyme, head, inch, lead, letters, rail_curve, rails, say, w
from bhb.figlib import figure

W, H = w(1), 3.50
PANELS = 4
PW = W / 2
STEP = 0.105
G = 0.36          # the distance of the two strands where letters stand between them


def strand(c, x0, x1, y, color=STRAND, width=2.0):
    c.path([(x0, y), (x1, y)], color=color, width=width)


def target(c, x, y, filled):
    """The element, joined into the open target. x is the left edge of the drawing; 2.5 wide."""
    n = 8 * STEP
    a, b = x + 0.12, x + 0.12 + n           # the letters at the left
    e0, e1 = b + 0.03, b + 0.61             # the element
    f0, f1 = e1 + 0.03, e1 + 0.03 + n       # the letters at the right
    up, lo = y + G / 2, y - G / 2
    # the old strands: the lower one holds the letters at the left, the upper one those at the right
    strand(c, x, a, up)
    strand(c, x, e0, lo)
    strand(c, e1, f1 + 0.09, up)
    strand(c, f1, f1 + 0.09, lo)
    letters(c, a + STEP / 2, lo + 0.09, "GTACCTCT", STEP)
    letters(c, f0 + STEP / 2, up - 0.09, "CATGGAGA", STEP)
    if filled:
        strand(c, a, e0, up, "accent", 2.2)
        strand(c, e1, f1, lo, "accent", 2.2)
        letters(c, a + STEP / 2, up - 0.09, "CATGGAGA", STEP, "accent")
        letters(c, f0 + STEP / 2, lo + 0.09, "GTACCTCT", STEP, "accent")
    for yy in (up, lo):
        strand(c, e0, e1, yy, ELEM, 3.0)
    for k in range(6):
        u = e0 + 0.055 + k * 0.094
        c.path([(u, lo), (u, up)], color=ELEM, width=0.7)
    return a, b, e0, e1, f0, f1, up, lo


@figure("g2-14-cut-and-paste", size=(W, H), aspect="equal",
        alt="Four panels. 1, bind: a double strand of DNA makes a loop whose two ends are held by two plum-coloured enzymes. 2, cut out: the loop with its enzymes is free, and the old DNA has a gap. 3, "
            "cut in: a new stretch of DNA is cut with a step of eight letters, CATGGAGA on the upper strand on the one side and its partner on the other, and the element is joined between them. 4, fill: "
            "both sides have two strands, and CATGGAGA stands at the left and at the right of the element.")
def paste(c):
    inch(c, W, H)
    c.path([(PW, 0.05), (PW, H - 0.05)], color="light", width=0.6)
    c.path([(0.05, 1.70), (W - 0.05, 1.70)], color="light", width=0.6)
    for k, name in enumerate(("1  bind", "2  cut out", "3  cut in", "4  fill")):
        head(c, 0.03 + PW * (k % 2) + (0.07 if k % 2 else 0), H - 0.12 if k < 2 else 1.55, name, "right")
    # 1
    x, y = PW / 2, 2.22
    loop = [(-0.13, 0.03), (-0.34, 0.30), (-0.33, 0.62), (0, 0.80), (0.33, 0.62), (0.34, 0.30), (0.13, 0.03)]
    rails(c, x - 1.15, x - 0.17, y)
    rails(c, x + 0.17, x + 1.15, y)
    rail_curve(c, [(x + a, y + b) for a, b in loop])
    enzyme(c, x - 0.15, y + 0.03, 0.17, 0.16)
    enzyme(c, x + 0.15, y + 0.03, 0.17, 0.16)
    say(c, x + 0.50, y + 0.62, "element", "right")
    say(c, x - 0.84, y + 0.48, "transposase")
    lead(c, (x - 0.60, y + 0.38), (x - 0.24, y + 0.12))
    say(c, x, 1.87, "the old place")
    # 2
    x = PW * 1.5
    rails(c, x - 1.15, x - 0.17, y)
    rails(c, x + 0.17, x + 1.15, y)
    rail_curve(c, [(x + a * 0.92, y + 0.38 + b * 0.92) for a, b in loop])
    enzyme(c, x - 0.15, y + 0.40, 0.17, 0.16)
    enzyme(c, x + 0.15, y + 0.40, 0.17, 0.16)
    say(c, x, 1.87, "the cell closes the gap")
    # 3 and 4
    y = 0.92
    for k in (0, 1):
        x = PW * k + 0.03 + 0.04 * k
        a, b, e0, e1, f0, f1, up, lo = target(c, x, y, bool(k))
        say(c, x + 0.02, up + 0.13, "5'")
        say(c, x + 0.02, lo - 0.13, "3'")
        say(c, f1 + 0.05, up + 0.13, "3'")
        say(c, f1 + 0.05, lo - 0.13, "5'")
        if k == 0:
            say(c, (a + b) / 2, up + 0.05, "gap", color="muted")
            say(c, (f0 + f1) / 2, lo - 0.05, "gap", color="muted")
        say(c, (e0 + e1) / 2, up + 0.16, "element")
    say(c, PW / 2, 0.33, "cut with a step of eight letters")
    say(c, PW / 2, 0.12, "in the new place")
    say(c, PW * 1.5, 0.33, "new strands fill the steps:")
    say(c, PW * 1.5, 0.12, "the target stands there twice")
