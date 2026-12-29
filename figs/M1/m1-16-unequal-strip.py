"""M1, Chapter 16, fig:m1-16-unequal-strip (section 2). Two genes on each partner become three and one by a pairing out of step."""

from _m1_16 import gene, inch, say
from bhb.figlib import figure, tint
from bhb.figlib.tikz import MAIN

PANELS = 4
LIGHT, DARK = tint("series1", 0.72), tint("series1", 0.05)
A, B = tint("series1", 0.45), "ink"
W, H = 2.55, 1.18
G, STEP = 0.42, 0.72


def line(c, x0, x1, y, color):
    c.path([(x0, y), (x1, y)], color=color, width=2.0)


def name(c, x, y, words, white=False):
    say(c, x + G / 2, y, words, color="white" if white else "ink")


@figure("m1-16-unequal-strip", size=(5.29, 3.35), panels=PANELS, cols=2, aspect="equal",
        alt="Four panels. Panel 1: two horizontal lines, each with two boxes, gene 1 and gene 2, in line above each other; the upper chromosome is light and the lower one dark. "
            "Panel 2: the upper line is shifted, so that its second box stands above the first box of the lower line. Panel 3: a cross joins the two lines at the pair of boxes "
            "that stand together. Panel 4: one line with three boxes, whose middle box is half light and half dark, and one line with a single box, half dark and half light.")
def strip(*panels):
    up, low = 0.86, 0.36
    for c in panels:
        inch(c, W, H)
    a, b, x, d = panels
    for c, shift in ((a, 0.0), (b, -STEP / 2), (x, -STEP / 2)):
        u, v = 0.70 + shift, 0.70 - shift
        line(c, u - 0.32, u + 2 * STEP + 0.02, up, A)
        line(c, v - 0.32, v + 2 * STEP + 0.02, low, B)
        for k in range(2):
            gene(c, u + k * STEP, up, G, LIGHT, high=0.24)
            gene(c, v + k * STEP, low, G, DARK, high=0.24)
            name(c, u + k * STEP, up, str(k + 1))
            name(c, v + k * STEP, low, str(k + 1), white=True)
    m = 0.70 + STEP / 2 + G / 2          # the middle of the pair of boxes that stand together
    for p, q in (((m - 0.12, up - 0.12), (m + 0.12, low + 0.12)), ((m + 0.12, up - 0.12), (m - 0.12, low + 0.12))):
        x.path([p, q], color="ink", width=1.6, layer=MAIN)
    # the products: light up to the middle of the pair and dark after it, and the other way round
    s = 0.34
    line(d, 0.10, s + STEP + G / 2, up, A)
    line(d, s + STEP + G / 2, s + 2 * STEP + G + 0.24, up, B)
    gene(d, s, up, G, LIGHT, high=0.24)
    gene(d, s + STEP, up, G / 2, LIGHT, high=0.24, color=None)
    gene(d, s + STEP + G / 2, up, G / 2, DARK, high=0.24, color=None)
    gene(d, s + STEP, up, G, None, high=0.24)
    gene(d, s + 2 * STEP, up, G, DARK, high=0.24)
    line(d, s + STEP - 0.32, s + STEP + G / 2, low, B)
    line(d, s + STEP + G / 2, s + STEP + G + 0.24, low, A)
    gene(d, s + STEP, low, G / 2, DARK, high=0.24, color=None)
    gene(d, s + STEP + G / 2, low, G / 2, LIGHT, high=0.24, color=None)
    gene(d, s + STEP, low, G, None, high=0.24)
    for c, words in zip(panels, ("in step", "out of step by one gene", "cut and joined crosswise", "three genes and one gene"), strict=True):
        c.caption = words
