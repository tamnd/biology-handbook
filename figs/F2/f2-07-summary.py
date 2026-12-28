"""F2, Chapter 7, fig:summary. The chapter in one picture: the mole bridge, concentration, and dilution."""

from _f2_07 import CODE, beaker, w
from _f2_kit import lines, panels
from bhb.figlib import figure, tint


def bridge(c):
    for i, words in enumerate(("mass (g)", "amount (mol)", "number")):
        y = 0.45 - 0.56 * i
        c.rounded_rect(-0.5, y - 0.13, 0.5, y + 0.13, 0.05, fill=tint("water", 0.7), width=0.9)
        c.text((0, y), words)
        if i:
            c.arrow((0, y + 0.42), (0, y + 0.15), width=1.0)
            c.text((0.05, y + 0.29), "$\\div M$" if i == 1 else "$\\times N_\\mathrm{A}$", pos="right")


def share(c):
    beaker(c, -0.35, 0.7, 0.9, 8, base=-0.4)


def thin(c):
    beaker(c, -0.72, 0.4, 0.7, 6, base=-0.35)
    c.arrow((-0.26, 0), (-0.04, 0), width=1.0)
    beaker(c, 0.03, 0.72, 0.7, 6, base=-0.35)


@figure("f2-07-summary", size=(w(0.95), 2.6),
        alt="Three panels. The first, three small boxes joined by arrows, mass in grams, amount in moles and number"
            " of entities, with the molar mass M and the Avogadro constant as the two links. The second, a beaker"
            " with a few particles, above the line concentration equals amount over volume, c equals n over V. The"
            " third, a small beaker of close particles and a larger beaker of the same particles spread out, above"
            " the words dilution keeps the particles and adds volume.")
def summary(c):
    panels(c, [("the mole bridge", bridge, None), ("concentration", share, "$c = n / V$"),
               ("dilution", thin, r"same particles,\\more volume")], pitch=1.67, high=2.2, middle=0.0)
