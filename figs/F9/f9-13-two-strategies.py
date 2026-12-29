"""F9, Chapter 13, fig:f9-13-two-strategies (03-two-teams-and-one-draft.md). Two ways to read a genome from scraps. Not to scale."""

from _f9_13 import FAINT, GREY, RED, SOFT, head, rect, say, w
from bhb.figlib import figure

W, H = w(1), 3.3
T = 0.10
REPEAT = [(0.62, 0.78), (1.72, 1.88)]      # the two copies of the repeat on a genome that is 2.4 long


def bar(c, x, y, a, b, fill="white", thick=T, width=0.9):
    """The part from a to b of the genome that begins at x, with the repeat in grey."""
    rect(c, x + a, y - thick / 2, x + b, y + thick / 2, fill=fill, color="ink", width=width)
    for p, q in REPEAT:
        p, q = max(p, a), min(q, b)
        if q > p:
            rect(c, x + p, y - thick / 2, x + q, y + thick / 2, fill=GREY, color="ink", width=width)


def down(c, x, y0, y1):
    c.arrow((x, y0), (x, y1), color="muted", width=1.1)


@figure("f9-13-two-strategies", size=(W, H), aspect="equal",
        alt="Two columns. The left column, clone by clone, shows a long bar cut into five large overlapping pieces that lie in order under it; one large piece is "
        "then cut into small scraps, and the scraps join into one line. The right column, whole-genome shotgun, shows the same long bar cut at once into many "
        "small scraps; the scraps join into two lines with a gap between them, and a grey block marks a repeat at the gap.")
def two_strategies(c):
    c.view(0, W, 0, H)
    for x, t in ((0.10, "clone by clone"), (2.82, "whole-genome shotgun")):
        head(c, x + 1.20, 3.18, t)
        say(c, x + 1.20, 2.92, "the genome")
        bar(c, x, 2.74, 0, 2.4)
    # left: five large pieces in order
    x = 0.10
    down(c, x + 1.20, 2.64, 2.46)
    say(c, x + 1.20, 2.36, "large pieces, in order")
    for k, (a, b) in enumerate(((0.0, 0.58), (0.46, 1.08), (0.96, 1.56), (1.44, 2.00), (1.88, 2.4))):
        bar(c, x, 2.18 - 0.14 * (k % 2), a, b, fill=RED if k == 1 else "white")
    down(c, x + 0.77, 1.94, 1.72)
    say(c, x + 1.20, 1.62, "scraps of one piece")
    s = 2.4 / 0.62
    for j, starts in enumerate(((0.46, 0.68, 0.90), (0.56, 0.80), (0.49, 0.74, 0.93))):
        for a in starts:
            b = min(a + 0.15, 1.08)
            u = x + (a - 0.46) * s
            rect(c, u, 1.40 - 0.13 * j, x + (b - 0.46) * s, 1.46 - 0.13 * j, fill=RED, color="ink", width=0.8)
            p, q = max(0.62, a), min(0.78, b)
            if q > p:
                rect(c, x + (p - 0.46) * s, 1.40 - 0.13 * j, x + (q - 0.46) * s, 1.46 - 0.13 * j, fill=GREY, color="ink", width=0.8)
    down(c, x + 1.20, 1.04, 0.82)
    bar(c, x, 0.62, 0, 2.4)
    say(c, x + 1.20, 0.36, "joined, piece by piece")
    # right: scraps of the whole genome
    x = 2.82
    down(c, x + 1.20, 2.64, 2.46)
    say(c, x + 1.20, 2.36, "scraps of everything")
    for j, starts in enumerate(((0.02, 0.38, 0.72, 1.02, 1.36, 1.70, 2.06), (0.16, 0.52, 0.86, 1.18, 1.52, 1.84, 2.20), (0.08, 0.30, 0.63, 0.96, 1.28, 1.73, 1.98), (0.22, 0.46, 0.76, 1.10, 1.46, 1.65, 2.12))):
        for a in starts:
            bar(c, x, 2.12 - 0.15 * j, a, min(a + 0.18, 2.4), thick=0.06, width=0.7)
    down(c, x + 1.20, 1.52, 0.82)
    say(c, x + 1.32, 1.24, "a computer finds", pos="right")
    say(c, x + 1.32, 1.07, "the overlaps", pos="right")
    bar(c, x, 0.62, 0, 0.74)
    bar(c, x, 0.62, 1.00, 2.4)
    say(c, x + 0.87, 0.62, "?", color="accent")
    say(c, x + 0.87, 0.36, "a gap at a repeat")
    rect(c, 1.72, 0.05, 1.90, 0.15, fill=GREY, color="ink", width=0.9)
    say(c, 1.98, 0.10, "the same letters at two places", pos="right")
    c.segment((2.66, 0.50), (2.66, 3.22), color="muted", width=0.8)
