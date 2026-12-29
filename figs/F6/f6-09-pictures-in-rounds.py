"""F6, Chapter 9, fig:f6-09-pictures-in-rounds (01-how-a-machine-reads-dna.md). Three of the many copies in one spot, over
four steps. A template hangs with its 5' end on the glass; the new strand grows from the top down, towards the glass."""

from _f6_09 import CASE, GLASS, LETTER, cell, head, rect, say, w
from bhb.figlib import figure, tint
from bhb.figlib.tikz import FILL

PANELS = 4
W, H = w(1), 2.62
PW = W / 4
S = 0.165
OLD = "TACGTG"  # the template, from the top (3') down to the glass (5')
FLIP = {"A": "T", "C": "G", "G": "C", "T": "A"}
GROUND = 0.98


def copy(c, x, new, capped):
    """One template with the new letters beside it. capped says whether the last new letter still has its dye and cap."""
    top = GROUND + len(OLD) * S
    c.segment((x, GROUND - 0.06), (x, GROUND), color="ink", width=1.6)
    for k, l in enumerate(OLD):
        cell(c, x, top - (k + 0.5) * S, S, l, width=0.6)
    for k in range(new):
        last = k == new - 1
        l = FLIP[OLD[k]]
        y = top - (k + 0.5) * S
        if last and capped:
            c.circle((x + S, y), 0.108, n=30, fill=tint(LETTER[l], 0.45), color=LETTER[l], width=1.0)
            cell(c, x + S, y, S, l, fill=tint(LETTER[l], 0.45), color=None)
        else:
            cell(c, x + S, y, S, l, fill=tint(LETTER[l], 0.80), width=0.6)


def glass(c, x0):
    rect(c, x0 + 0.05, GROUND - 0.14, x0 + PW - 0.05, GROUND - 0.06, fill=CASE, color="ink", width=0.7)


@figure("f6-09-pictures-in-rounds", size=(W, H), aspect="equal",
        alt="Four panels. In each stand three copies of one piece of DNA side by side on a plate of glass, with a new strand growing beside each from the top down, and a round spot below shows what the camera sees. Panel one, round 1: a "
            "coloured A sits beside the first letter, T, of each copy. Panel two, the picture: the same three copies, and the spot has the colour of A. Panel three, clean: the dyes are gone and the spot is empty. Panel four, many rounds later: two copies "
            "are at the letter C while the third is one step behind at G, and the spot shows two colours.")
def rounds(c):
    c.view(0, W, 0, H)
    heads = ("one letter joins", "a picture", "dye and cap off", "rounds later")
    state = ([(1, True)] * 3, [(1, True)] * 3, [(1, False)] * 3, [(4, True), (3, True), (4, True)])
    for p in range(4):
        x0 = p * PW
        if p:
            c.segment((x0, 0.10), (x0, H - 0.10), color="light", width=0.6)
        head(c, x0 + 0.14, H - 0.20, str(p + 1))
        say(c, x0 + 0.23, H - 0.20, heads[p], pos="right")
        glass(c, x0)
        for k, (new, capped) in enumerate(state[p]):
            copy(c, x0 + 0.25 + k * 0.37, new, capped)
        if p == 0:
            say(c, x0 + 0.25, GROUND + 6 * S + 0.12, "3'")
            say(c, x0 + 0.095, GROUND + 0.5 * S, "5'")
        x, y, r = x0 + PW / 2, 0.42, 0.20
        if p == 1:
            c.circle((x, y), r, n=48, fill=tint("series1", 0.35), color="ink", width=1.0)
        elif p == 3:
            c.circle((x, y), r, n=48, fill=tint("series2", 0.35), color="ink", width=1.0)
            c.polygon(wedge(x, y, r), fill=tint("series3", 0.35), color="ink", width=0.8)
        else:
            c.circle((x, y), r, n=48, fill="white", color="ink", width=1.0, dash="dashed")


def wedge(x, y, r):
    import math
    pts = [(x, y)]
    for k in range(21):
        a = math.radians(90 - 6 * k)
        pts.append((x + r * math.cos(a), y + r * math.sin(a)))
    return pts
