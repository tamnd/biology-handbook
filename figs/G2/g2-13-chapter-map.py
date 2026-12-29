"""G2, Chapter 13, fig:g2-13-chapter-map (index.md). Six sections in two rows, with a small picture for each."""

from _g2_13 import GEL, KAN, OTHER, STRAND, enzyme, head, inch, ring, say, strands, vial
from bhb.figlib import BACK, FILL, MAIN, figure

W, H = 5.29, 3.12
BW, BH = 1.62, 1.12


def cut(c, x, y):
    strands(c, x - 0.62, x + 0.62, y, gap=0.07, width=1.8)
    enzyme(c, x, y, 1.15)


def sort(c, x, y):
    c.rounded_rect(x - 0.42, y - 0.32, x + 0.42, y + 0.34, 0.03, fill=GEL, color="muted", width=0.8, layer=BACK)
    for dx, hs in ((-0.25, (0.14,)), (0.0, (0.05, -0.16)), (0.25, (0.16, -0.04, -0.23))):
        c.segment((x + dx - 0.08, y + 0.27), (x + dx + 0.08, y + 0.27), color="white", width=2.4, layer=FILL)
        for h in hs:
            c.segment((x + dx - 0.08, y + h), (x + dx + 0.08, y + h), color="ink", width=2.0, layer=MAIN)


def stick(c, x, y):
    a, b = 0.05, -0.05
    c.segment((x - 0.62, y + a), (x - 0.20, y + a), color=STRAND[0], width=3)
    c.segment((x - 0.62, y + b), (x + 0.04, y + b), color=STRAND[1], width=3)
    c.segment((x - 0.02, y + a), (x + 0.62, y + a), color=OTHER[0], width=3)
    c.segment((x + 0.22, y + b), (x + 0.62, y + b), color=OTHER[1], width=3)


def carry(c, x, y):
    ring(c, x, y, 0.29, gene=(0.06, 0.32), color=KAN, wide=1.7, gap=0.06, thick=5)


def letter(c, x, y):
    c.path([(x - 0.27, y - 0.32), (x + 0.27, y - 0.32), (x + 0.27, y + 0.24), (x + 0.17, y + 0.34), (x - 0.27, y + 0.34)], closed=True, fill="white", color="ink", width=1.0)
    c.path([(x + 0.17, y + 0.34), (x + 0.17, y + 0.24), (x + 0.27, y + 0.24)], color="ink", width=0.8)
    for k, w in enumerate((0.26, 0.40, 0.40, 0.36)):
        yy = y + 0.17 - 0.095 * k
        c.segment((x - 0.20, yy), (x - 0.20 + w, yy), color="muted", width=1.1)
    c.spline([(x - 0.18, y - 0.24), (x - 0.10, y - 0.19), (x - 0.06, y - 0.25), (x + 0.02, y - 0.20), (x + 0.10, y - 0.24)], color="series1", width=1.2)


def bottle(c, x, y):
    vial(c, x, y - 0.33, 0.60)


@figure("g2-13-chapter-map", size=(W, H),
        alt="Six numbered boxes in two rows, joined by arrows. First row, the tools: 1 enzymes that cut, with an enzyme on DNA; 2 sort by length, with bands in a gel; 3 ends that stick, with a grey and an orange piece. "
            "Second row, what they changed: 4 a ring, with a plasmid; 5 a letter, with a signed sheet; 6 insulin, with a small bottle.")
def chapter_map(c):
    inch(c, W, H)
    stops = [("1  enzymes that cut", cut), ("2  sort by length", sort), ("3  ends that stick", stick), ("4  a ring", carry), ("5  a letter", letter), ("6  insulin", bottle)]
    xs = [0.02 + BW / 2, W / 2, W - 0.02 - BW / 2]
    ys = [2.28, 0.70]
    head(c, 0.04, H - 0.12, "The tools", pos="right")
    head(c, 0.04, ys[1] + BH / 2 + 0.16, "What they changed", pos="right")
    for k, (words, icon) in enumerate(stops):
        x, y = xs[k % 3], ys[k // 3]
        c.rounded_rect(x - BW / 2, y - BH / 2, x + BW / 2, y + BH / 2, 0.08, color="muted", width=0.8, fill="white", layer=BACK)
        icon(c, x, y + 0.13)
        say(c, x, y - 0.41, words)
        if k % 3 < 2:
            c.arrow((x + BW / 2 + 0.01, y), (xs[k % 3 + 1] - BW / 2 - 0.01, y), color="ink", width=1.6)
    ym = (ys[0] + ys[1]) / 2
    xk = xs[0] + 0.72
    c.path([(xs[2], ys[0] - BH / 2), (xs[2], ym), (xk, ym), (xk, ys[1] + BH / 2 + 0.01)], color="ink", width=1.6, arrow="->")
