"""F2, Chapter 10, fig:peanut-bar. The measured energy per gram against the food label."""

from _f2_10 import CODE, w
from _f2_kit import lines
from bhb.figlib import figure, tint

KJ = 0.085          # inches for a kilojoule per gram
MEASURED, LABEL = 21 * KJ, 24 * KJ


@figure("f2-10-peanut-bar", size=(w(0.7), 2.9),
        alt="A bar chart of energy per gram in kilojoules, with two bars. The left bar, measured by burning under a"
            " can, reaches about 21. The right bar, the food label value, reaches about 24. The measured bar is a"
            " little shorter than the label bar. A dashed box and a bracket above the measured bar fill the gap up to"
            " the height of the label bar and are marked heat that escaped.")
def peanut_bar(c):
    c.arrow((0, 0), (0, 27 * KJ), width=0.9)
    c.text((0, 27 * KJ + 0.03), "energy (kJ/g)", pos="above")
    for v in (0, 10, 20):
        c.tick((0, v * KJ), (1, 0))
        c.text((-0.03, v * KJ), str(v), pos="left")
    for x, top, words, number in ((0.3, MEASURED, r"measured\\under a can", "about 21"),
                                  (2.1, LABEL, r"on the food\\label", "about 24")):
        c.polygon([(x, 0), (x + 0.8, 0), (x + 0.8, top), (x, top)], fill=tint("ink", 0.8), width=0.9)
        c.text((x + 0.4, top - 0.14), number)
        lines(c, (x + 0.4, -0.04), words, pos="below")
    c.path([(0.3, MEASURED), (0.3, LABEL), (1.1, LABEL), (1.1, MEASURED)], color="accent", width=0.8, dash="dashed")
    c.brace((1.14, LABEL), (1.14, MEASURED), color="accent")
    lines(c, (1.28, (LABEL + MEASURED) / 2), r"heat that\\escaped", pos="right", align="left", color="accent")
