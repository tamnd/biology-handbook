"""F1, Chapter 5, fig:counting-bridge. The three stations of the counting bridge, grams, moles and molecules, joined
by arrows that run both ways. Divide by the molar mass to go from grams to moles; times Avogadro's number to go from
moles to molecules.
"""

from _f1_05 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


# (the lower edge, title, subtitle), in inches
BANDS = [(2.1, "grams", "a mass on a balance"), (1.05, "moles", "an amount of substance"), (0.0, "molecules", "a count")]


@figure("f1-05-counting-bridge", size=(w(0.8), 2.8), aspect="equal",
        alt="A bridge with three rungs drawn as three stacked bands joined by arrows that point both ways. The"
            " top band is labelled grams, a mass you read off a balance. The middle band is labelled moles, the"
            " amount of substance. The bottom band is labelled molecules, the count. The arrow from grams to"
            " moles is labelled divide by the molar mass. The arrow from moles to molecules is labelled times"
            " Avogadro's number. The arrows back are labelled times the molar mass and divide by Avogadro's"
            " number, so the bridge is crossed in either direction. The picture shows that a mass becomes a"
            " count, and a count becomes a mass, through the mole.")
def counting_bridge(c):
    # the unit of the canvas is one inch
    for y, title, sub in BANDS:
        c.rounded_rect(0.0, y, 4.1, y + 0.5, 0.06, color="ink", width=1.1, fill=tint("accent", 0.92))
        c.text((2.05, y + 0.34), "\\strut " + title, size="normalsize")
        c.text((2.05, y + 0.14), "\\strut " + sub, size="footnotesize", color="mutedtext")
    down = ["divide by the molar mass", "times Avogadro's number"]
    up = ["times the molar mass", "divide by Avogadro's number"]
    for (y, _, _), one, two in zip(BANDS, down, up):
        c.arrow((1.93, y - 0.03), (1.93, y - 0.52), color="accent", width=0.9)
        c.text((1.85, y - 0.275), "\\strut " + one, pos="left", size="footnotesize", color="accent", gap=0)
        c.arrow((2.17, y - 0.52), (2.17, y - 0.03), color="muted", width=0.9)
        c.text((2.25, y - 0.275), "\\strut " + two, pos="right", size="footnotesize", color="mutedtext", gap=0)
