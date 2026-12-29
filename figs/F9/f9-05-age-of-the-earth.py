"""F9, Chapter 5, fig:f9-05-age-of-the-earth. Four answers on one scale of tens (Ussher, Darwin, Thomson, today)."""

import math

from _f9_05 import CODE, w, words  # noqa: F401
from bhb.figlib import figure

LEFT, U = 5.0, 1.42                        # the place of 1,000 years, and the units for one factor of ten
POWERS = [(3, "1,000"), (6, "1 million"), (9, "1 billion")]


def at(years):
    return LEFT + U * (math.log10(years) - 3)


ROWS = [("Ussher, 1658", "written history", 5660, None, "5,660", "right"),
        ("Darwin, 1859", "one cliff", 306662400, None, "307 million", "left"),
        ("Thomson, 1862", "the heat of the Earth", 20e6, 400e6, "20 to 400 million", "left"),
        ("today", "radioactive atoms", 4.54e9, None, "4.54 billion", "left")]


@figure("f9-05-age-of-the-earth", size=(w(1), 2.35), aspect="equal",
        alt="A scale of years from one thousand to ten billion, where each step is ten times the one before. Ussher,"
            " 1658: a dot near 5,660 years. Darwin, 1859, for the Weald: a dot at 307 million. Thomson, 1862: a bar from"
            " 20 to 400 million. Radioactive clocks today: a dot at 4.54 billion.")
def ages(c):
    c.view(0, 15.87, -1.35, 5.6)
    for k in range(3, 11):
        x = LEFT + U * (k - 3)
        c.segment((x, 0), (x, 5.45), color="light", width=0.6)
        c.segment((x, -0.12), (x, 0.12), color="muted", width=1.0)
    c.segment((LEFT, 0), (LEFT + 7 * U + 0.4, 0), color="muted", width=1.2)
    for k, name in POWERS:
        c.text((LEFT + U * (k - 3), -0.5), "\\strut " + name, pos="center", size="footnotesize", color="mutedtext")
    c.text((LEFT + 4.5 * U, -1.05), "\\strut years, each line ten times the one before", pos="center",
           size="footnotesize", color="mutedtext")
    for k, (who, what, a, b, value, side) in enumerate(ROWS):
        y = 4.85 - 1.3 * k
        c.text((0.1, y + 0.22), "\\strut " + who, pos="right", size="footnotesize", color="ink")
        c.text((0.1, y - 0.25), "\\strut " + what, pos="right", size="footnotesize", color="mutedtext")
        if b:
            c.polygon([(at(a), y - 0.2), (at(b), y - 0.2), (at(b), y + 0.2), (at(a), y + 0.2)], fill="accent",
                      color="accent", width=0.8)
        else:
            c.point((at(a), y), color="accent", r=3.6)
        c.text((at(a) + (0.12 if side == "right" else -0.12), y), "\\strut " + value, pos=side, size="footnotesize",
               color="ink", halo=True)
