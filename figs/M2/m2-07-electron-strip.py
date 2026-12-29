"""M2, Chapter 7, fig:m2-07-electron-strip. The way of two electrons from NADH to oxygen, in four steps. To one scale."""

from _m2_07 import CYTC, III, IV, RED, I, bend, electron, inch, membrane, protein, quinone, square
from bhb.figlib import figure

PANELS = 4
S = 0.047


def base(c, y0=-0.52, y1=0.86):
    inch(c)
    c.view(0.0, 2.46, y0, y1)
    membrane(c, [(-0.1, 0), (0.8, 0), (1.6, 0), (2.56, 0)], S)


@figure(
    "m2-07-electron-strip",
    size=(5.35, 3.6),
    panels=PANELS,
    cols=2,
    share=True,
    alt=(
        "Four panels with the membrane as a brown band. One: at the top of the arm of complex I a full square, NADH, leaves two red"
        " electrons, and seven dots lead down to the membrane. Two: ubiquinone takes the two electrons and moves in the membrane from"
        " complex I to complex III. Three: complex III passes the electrons one at a time to cytochrome c below it. Four: cytochrome c"
        " brings electrons to complex IV, where oxygen comes in from above and water leaves."
    ))
def draw(one, two, three, four):
    base(one)
    to = protein(one, I, (1.42, 0.0), S)
    square(one, (0.30, 0.76), r=0.065, word="above")
    electron(one, tuple(to(-10.6, 13.6)))
    electron(one, tuple(to(-9.0, 14.0)))
    bend(one, (0.38, 0.73), tuple(to(-11.4, 12.6)), up=0.04, color=RED, width=1.2)
    quinone(one, tuple(to(-5.0, 1.0)), S, full=False, r=0.05)
    one.caption = "NADH unloads"

    base(two)
    protein(two, I, (0.68, 0.0), S)
    protein(two, III, (2.12, 0.0), S)
    quinone(two, (1.50, 0.03), S, full=True, r=0.055)
    electron(two, (1.51, 0.18), 0.04)
    electron(two, (1.61, 0.18), 0.04)
    two.arrow((1.36, 0.36), (1.78, 0.36), color=RED, width=1.4)
    two.text((1.40, -0.42), "ubiquinone", color=RED)
    two.caption = "ubiquinone carries two"

    base(three)
    protein(three, III, (0.75, 0.0), S)
    protein(three, CYTC, (0.94, -0.375), S)
    electron(three, (1.06, -0.23), 0.04)
    three.arrow((1.12, -0.385), (1.62, -0.385), color=RED, width=1.4)
    three.text((1.13, -0.20), r"cytochrome \textit{c}", pos="right", color=RED, gap=4)
    three.caption = "then one at a time"

    base(four)
    protein(four, IV, (1.23, 0.0), S)
    protein(four, CYTC, (0.72, -0.36), S)
    electron(four, (0.66, -0.20), 0.04)
    bend(four, (0.83, -0.33), (1.16, -0.18), up=-0.05, color=RED, width=1.4)
    four.label((0.62, 0.68), r"\mathrm{O_2}", pos="center")
    four.label((1.94, 0.68), r"2\,\mathrm{H_2O}", pos="center")
    bend(four, (0.75, 0.66), (1.14, 0.06), up=0.12, width=1.2, layer=5)
    bend(four, (1.30, 0.06), (1.72, 0.66), up=0.12, width=1.2, layer=5)
    four.caption = "four of them, one oxygen"
