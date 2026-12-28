"""L5, Chapter 6, fig:l5-06-summary (summary.md). Five stops from far to near, and a phone whose name is a guess to test."""

from _l5_06 import CODE, WOOD, Leaf, dome, feather, head, lines, person, two_wings, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.75
BW, BH, Y = 0.88, 0.88, 1.72


def tree(c, x, y):
    dome(c, x + 0.04, y - 0.38, 0.74, "sum-1", wide=0.36, low=0.26)
    person(c, x - 0.33, y - 0.38, 0.13)


def twig(c, x, y):
    c.path([(x, y - 0.38), (x, y + 0.36)], color="membrane", width=2.6)
    for b in (-0.22, 0.10):
        for a in (28, 152):
            Leaf((x, y + b), a, 0.34, 0.15).draw(c, veins=0, width=0.8)


def bud(c, x, y):
    c.path([(x - 0.28, y - 0.36), (x - 0.28, y + 0.36)], color="ink", width=8.6)
    c.path([(x - 0.28, y - 0.35), (x - 0.28, y + 0.35)], color=WOOD, width=7.0)
    c.path([(x - 0.22, y - 0.20), (x + 0.0, y - 0.10)], color="ink", width=1.4)
    Leaf((x + 0.0, y - 0.10), 25, 0.42, 0.24).draw(c, veins=0, width=0.8)
    c.polygon(sh.place(sh.spline([(-0.06, 0), (-0.07, 0.08), (0, 0.24), (0.07, 0.08), (0.06, 0)], 8, closed=True), (x - 0.16, y - 0.13), -14), fill=tint("rna", 0.45), color="ink", width=0.9)


def ground(c, x, y):
    c.polygon([(x - 0.34, y - 0.30), (x - 0.27, y - 0.20), (x - 0.27, y + 0.36), (x - 0.03, y + 0.36), (x - 0.03, y - 0.20), (x + 0.04, y - 0.30)], fill=WOOD, color="ink", width=0.9)
    for a, b, h in ((-0.21, 0.24, 0.16), (-0.12, 0.10, 0.18), (-0.21, -0.06, 0.16), (-0.10, -0.18, 0.12)):
        c.segment((x + a, y + b), (x + a + 0.01, y + b - h), color="ink", width=0.8)
    c.segment((x - 0.40, y - 0.30), (x + 0.40, y - 0.30), color="muted", width=0.8)
    two_wings(c, x + 0.21, y - 0.20, 0.36)


def name(c, x, y):
    c.polygon([(x - 0.34, y - 0.20), (x + 0.20, y - 0.20), (x + 0.36, y), (x + 0.20, y + 0.20), (x - 0.34, y + 0.20)], fill="white", color="ink", width=1.0)
    c.circle((x + 0.23, y), 0.035, color="ink", fill="white", width=0.8, n=20)
    for k in (0.08, -0.08):
        c.segment((x - 0.26, y + k), (x + 0.10, y + k), color="muted", width=1.2)


STOPS = [(tree, ["whole", "tree"], ["habit and", "outline?"]), (twig, ["twig"], ["pairs or", "one by", "one?"]), (bud, ["bud"], ["leaf or", "leaflet?"]),
         (ground, ["bark and", "ground"], ["what fell?"]), (name, ["name"], ["sure,", "likely,", "unsure?"])]


@figure("l5-06-summary", size=(W, H), aspect="equal",
        alt="Five boxes in a row with arrows: whole tree, twig, bud, bark and ground, name. Under each box stands its question: habit and outline? pairs or one"
            " by one? leaf or leaflet? what fell? sure, likely, unsure? A dashed arrow leads from a phone to the name, with the words: a guess to test.")
def summary(c):
    c.view(0, W, 0, H)
    step = (W - BW - 0.04) / 4
    xs = [0.02 + BW / 2 + step * k for k in range(5)]
    for p, q in zip(xs, xs[1:]):
        c.path([(p + BW / 2 + 0.03, Y), (q - BW / 2 - 0.03, Y)], color="accent", width=1.2, arrow="->")
    for x, (draw, top, ask) in zip(xs, STOPS):
        c.rounded_rect(x - BW / 2, Y - BH / 2, x + BW / 2, Y + BH / 2, 0.05, color="ink", fill="white", width=0.9)
        draw(c, x, Y)
        for k, one in enumerate(top):
            head(c, x, Y + BH / 2 + 0.14 + 0.17 * (len(top) - 1 - k), one)
        lines(c, x, Y - BH / 2 - 0.15, ask)
    x = xs[3] - 0.15
    c.rounded_rect(x - 0.15, 0.12, x + 0.15, 0.66, 0.04, color="ink", fill="white", width=1.0)
    Leaf((x, 0.24), 90, 0.30, 0.16).draw(c, veins=0, width=0.8, rib=0.7)
    c.path([(x + 0.22, 0.44), (xs[4], 0.44), (xs[4], 0.56)], color="accent", width=1.1, dash="dashed", arrow="->")
    lines(c, x - 0.25, 0.44, ["a guess to test"], pos="left", color="accent")
