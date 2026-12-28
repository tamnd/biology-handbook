"""G1, Chapter 5, fig:penetrance-expressivity. Two panels for two different ideas. On the left, penetrance: six

carriers of the same genotype, four of whom show the trait and two of whom do not, so the trait is not fully
penetrant. On the right, expressivity: five carriers who all show the trait but each to a different degree
[@vogt1926].
"""

from _g1_05 import CODE, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import tint


@figure("g1-05-penetrance-expressivity", size=(w(1), 2.3), aspect="equal",
        alt="Two panels. The left panel, penetrance, shows six discs of the same genotype in a row: four are filled,"
            " meaning they show the trait, and two are open, meaning they do not. A caption reads same genotype, four"
            " of six show the trait. The right panel, expressivity, shows five filled discs in a row whose shading"
            " runs from faint to strong. A caption reads all show it, each to a different degree. A thin line divides"
            " the two panels.")
def penetrance_expressivity(c):
    c.text((2.9, 5.0), "penetrance", pos="center", size="footnotesize")
    c.text((2.9, 4.35), "does it show at all?", pos="center", size="footnotesize", color="mutedtext")
    shows = [True, True, True, True, False, False]
    for k, on in enumerate(shows):
        x = 0.9 + 0.78 * k
        c.circle((x, 2.9), 0.3, color="ink", width=1.0, fill=("accent" if on else "white"))
    c.text((2.9, 1.7), "same genotype; 4 of 6 show it", pos="center", size="footnotesize", color="ink")

    c.segment((6.0, 1.2), (6.0, 4.9), color="light", width=0.8)

    c.text((9.1, 5.0), "expressivity", pos="center", size="footnotesize")
    c.text((9.1, 4.35), "how strongly does it show?", pos="center", size="footnotesize", color="mutedtext")
    for k, share in enumerate([0.8, 0.6, 0.4, 0.2, 0.0]):
        x = 7.1 + 0.8 * k
        c.circle((x, 2.9), 0.3, color="ink", width=1.0, fill=tint("accent", share))
    c.text((9.1, 1.7), "all show it, each to a degree", pos="center", size="footnotesize", color="ink")
