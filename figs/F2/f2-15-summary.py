"""F2, Chapter 15, fig:summary. The chapter in one picture: the pair, the equation, the open buffer of blood."""

from _f2_13 import BLOOD, WALL, lungs
from _f2_15 import CODE, acid, base, w
from _f2_kit import panels
from bhb.figlib import figure


def pair(c):
    acid(c, -0.4, 0.05, r=0.13)
    base(c, 0.4, 0.05, r=0.13)
    c.label((-0.36, 0.24), r"\mathrm{HA}", pos="above")
    c.label((0.4, 0.24), r"\mathrm{A^-}", pos="above")
    c.arrow((-0.4, -0.42), (-0.4, -0.18), color="accent", width=1.4)
    c.arrow((0.4, -0.42), (0.4, -0.18), color="accent", width=1.4)
    c.label((-0.4, -0.42), r"\mathrm{OH^-}", pos="below")
    c.label((0.4, -0.42), r"\mathrm{H^+}", pos="below")


def equation(c):
    c.segment((-0.6, 0.18), (0.6, 0.18), width=1.2)
    for x in (-0.6, -0.3, 0, 0.3, 0.6):
        c.tick((x, 0.18), (0, 1))
    c.segment((0, 0.08), (0, 0.3), color="accent", width=2.0)
    c.label((0, 0.32), r"\mathrm{p}K_\mathrm{a}", pos="above", color="accent")
    c.label((0.6, 0.24), r"\mathrm{pH}", pos="above")
    c.label((0, -0.24), r"\mathrm{pH}=\mathrm{p}K_\mathrm{a}+\log\frac{[\mathrm{A^-}]}{[\mathrm{HA}]}", pos="center")


def vessel(c):
    c.polygon([(-0.72, -0.42), (0.72, -0.42), (0.72, -0.14), (-0.72, -0.14)], fill=BLOOD, color=None)
    for y in (-0.42, -0.14):
        c.segment((-0.72, y), (0.72, y), color=WALL, width=1.3)
    c.label((0, -0.28), r"\mathrm{pH}\ 7.4", pos="center")
    lungs(c, -0.38, 0.28, 0.66)
    c.spline([(0.42, 0.45), (0.28, 0.4), (0.24, 0.24), (0.3, 0.08), (0.42, 0.07), (0.44, 0.17), (0.4, 0.26), (0.46, 0.35)], closed=True,
             fill="#b9655a", width=1.0)
    c.path([(0.42, 0.25), (0.53, 0.2), (0.55, -0.12)], color="#d9b54a", width=1.4)


@figure("f2-15-summary", size=(w(0.95), 2.6),
        alt="Three panels. The left panel, the pair, shows a weak acid HA and a conjugate base A minus, with an added"
            " acid caught by A minus and an added base caught by HA. The middle panel, the equation, shows a pH scale"
            " with pKa marked in the middle and the line pH equals pKa plus log of the ratio of base to acid. The"
            " right panel, the open buffer, shows a blood vessel between a lung and a kidney, with the lung setting"
            " the carbon dioxide and the kidney setting the hydrogencarbonate, holding pH 7.4.")
def summary(c):
    panels(c, [("the pair", pair, r"each partner\\catches one"), ("the equation", equation, r"the ratio\\sets the pH"),
               ("the open buffer", vessel, r"lung sets CO$_2$,\\kidney sets HCO$_3^-$")], pitch=1.67, high=2.2)
