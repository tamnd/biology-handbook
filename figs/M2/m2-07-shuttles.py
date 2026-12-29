"""M2, Chapter 7, fig:m2-07-shuttles. Two ways for the electrons of cytosolic NADH. The matrix is above the membrane."""

from _m2_07 import PLUM, RED, bend, electron, inch, lines, membrane, quinone, square
from bhb.figlib import figure

PANELS = 2
S = 0.05


def base(c):
    inch(c)
    c.view(0.0, 2.56, -1.30, 1.22)
    membrane(c, [(-0.1, 0), (0.9, 0), (1.7, 0), (2.7, 0)], S)


@figure(
    "m2-07-shuttles",
    size=(5.35, 3.15),
    panels=PANELS,
    share=True,
    alt=(
        "Two panels with the inner membrane as a band, the matrix above it and the outside below. Left, malate with aspartate: outside,"
        " oxaloacetate takes the electrons of NADH and becomes malate; malate goes up through the membrane; in the matrix it becomes"
        " oxaloacetate and a new NADH; a dashed arrow, aspartate, goes back down. Right, glycerol 3-phosphate: outside, NADH turns"
        " dihydroxyacetone phosphate into glycerol 3-phosphate, and an enzyme in the membrane passes two electrons to ubiquinone."
    ))
def draw(a, b):
    base(a)
    a.text((0.50, -0.66), "oxaloacetate")
    a.text((2.12, -0.66), "malate")
    a.arrow((0.98, -0.66), (1.84, -0.66), width=1.3)
    square(a, (0.92, -1.06), r=0.065, word="left")
    square(a, (1.78, -1.06), full=False, r=0.065)
    bend(a, (1.02, -1.02), (1.70, -1.02), up=-0.13, color=RED, width=1.4)
    a.arrow((2.12, -0.50), (2.12, 0.50), width=1.3, layer=5)
    a.text((2.12, 0.66), "malate")
    a.text((0.50, 0.66), "oxaloacetate")
    a.arrow((1.84, 0.66), (0.98, 0.66), width=1.3)
    square(a, (1.78, 1.05), full=False, r=0.065)
    square(a, (0.92, 1.05), r=0.065, word="left")
    bend(a, (1.70, 1.01), (1.02, 1.01), up=-0.13, color=RED, width=1.4)
    a.arrow((0.50, 0.50), (0.50, -0.50), width=1.3, dash="densely dashed", layer=5)
    a.text((0.56, -0.30), "as aspartate", pos="right", gap=0)
    a.caption = "malate with aspartate"

    base(b)
    lines(b, (0.62, -0.72), "dihydroxyacetone|phosphate")
    lines(b, (2.10, -0.72), "glycerol|3-phosphate")
    b.arrow((1.18, -0.80), (1.68, -0.80), width=1.3)
    square(b, (0.92, -1.17), r=0.065, word="left")
    square(b, (1.78, -1.17), full=False, r=0.065)
    bend(b, (1.02, -1.13), (1.70, -1.13), up=-0.13, color=RED, width=1.4)
    b.rounded_rect(1.12, -0.22, 1.62, 0.05, 0.10, fill=PLUM, color="protein", width=1.0, layer=2)
    b.path([(2.02, -0.52), (1.88, -0.36), (1.6, -0.29), (1.2, -0.29), (0.86, -0.36), (0.74, -0.52)], width=1.3, arrow="->", smooth=True)
    electron(b, (1.32, -0.10), 0.042)
    electron(b, (1.43, -0.10), 0.042)
    quinone(b, (1.80, 0.02), S, full=True, r=0.05)
    bend(b, (1.52, -0.07), (1.75, -0.02), up=-0.04, color=RED, width=1.2, layer=5)
    b.text((1.80, 0.12), "ubiquinone", pos="above", color=RED, gap=1)
    b.text((0.08, 0.66), "matrix", pos="right", color="muted", gap=0)
    b.text((0.60, 0.17), "enzyme", gap=0)
    b.segment((0.85, 0.14), (1.17, -0.04), width=0.6, layer=6)
    b.caption = "glycerol 3-phosphate"
