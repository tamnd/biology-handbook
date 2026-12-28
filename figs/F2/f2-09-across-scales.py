"""F2, Chapter 9, fig:across-scales. Five rising steps, from one strike to the whole atmosphere. At every scale the
partial pressure of oxygen decides."""

from _f2_09 import CODE, air, cell, column, molecule, mountain, w
from _f2_kit import stairs
from bhb.figlib import figure, tint


def one_strike(c):
    c.segment((-0.2, 0.17), (-0.2, -0.17), width=1.8)
    molecule(c, (0.18, 0), 0.045)
    c.arrow((0.12, 0), (-0.17, 0), color="accent", width=1.0)


def many(c):
    c.rounded_rect(-0.24, -0.24, 0.24, 0.24, 0.03, width=1.0)
    air(c, (-0.18, -0.18, 0.18, 0.18), 12, seed=2)


def breath(c):
    # the windpipe ends in an alveolus
    c.circle((0, -0.06), 0.24, fill=tint("water", 0.75), width=1.0)
    c.polygon([(-0.05, 0.16), (0.05, 0.16), (0.05, 0.34), (-0.05, 0.34)], fill=tint("water", 0.75), color=None)
    for x in (-0.05, 0.05):
        c.segment((x, 0.17), (x, 0.34), width=1.0)
    c.label((0, -0.06), r"p_{\mathrm{O}_2}", pos="center")


def atmosphere(c):
    column(c, -0.42, -0.3, 0.2, 0.6, 22, r=0.018)
    mountain(c, 0.13, -0.3, 0.62, 0.6)


STEPS = [
    (one_strike, 0.19, "one strike", r"almost\\nothing"),
    (many, 0.26, "many strikes", "a pressure"),
    (breath, 0.34, "a breath", r"a partial\\pressure"),
    (cell, 0.21, "the blood", r"fills to a\\saturation"),
    (atmosphere, 0.31, "the atmosphere", r"the share\\stays 1/5"),
]


@figure("f2-09-across-scales", size=(w(1), 2.9),
        alt="A ladder of five steps rising in size from left to right. Step one, a single molecule that hits a wall,"
            " labelled one strike, almost nothing. Step two, a box of flying molecules, their many strikes adding to"
            " a pressure. Step three, a breath drawn into a lung, with the oxygen partial pressure marked on the"
            " alveolus. Step four, a red blood cell with haemoglobin filling to a saturation set by that partial"
            " pressure. Step five, the whole atmosphere as a column against a mountain, the pressure and the oxygen"
            " partial pressure falling with height. An arrow along the bottom reads: at every scale, the partial"
            " pressure decides.")
def across_scales(c):
    stairs(c, STEPS, "at every scale, the partial pressure decides")
