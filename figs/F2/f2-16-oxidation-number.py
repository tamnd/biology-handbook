"""F2, Chapter 16, fig:oxidation-number. The oxidation number of carbon climbs from methane to carbon dioxide; each
step up is an oxidation."""

from _f2_16 import CODE, w  # noqa: F401
from bhb.figlib import figure

RUNGS = [
    (-4, r"\mathrm{CH_4}", "methane"),
    (-2, r"\mathrm{CH_3OH}", "methanol"),
    (0, r"\mathrm{HCHO}", "methanal"),
    (+2, r"\mathrm{HCOOH}", "methanoic acid"),
    (+4, r"\mathrm{CO_2}", "carbon dioxide"),
]


def y_of(n):
    return 1.0 + (n + 4) * 0.75


@figure("f2-16-oxidation-number", size=(w(0.82), 3.3), aspect="auto",
        alt="A vertical scale of the oxidation number of carbon, marked from minus four at the bottom to plus four at"
            " the top. Five carbon compounds sit at their oxidation numbers, from the bottom up: methane at minus four,"
            " methanol at minus two, methanal at zero, methanoic acid at plus two and carbon dioxide at plus four. An"
            " arrow pointing up the scale is labelled oxidation, the number rises, electrons lost. An arrow pointing"
            " down is labelled reduction, the number falls, electrons gained.")
def oxidation_number(c):
    x = 2.2
    c.path([(x, y_of(-4) - 0.3), (x, y_of(4) + 0.3)], color="ink", width=1.1)
    for n, formula, name in RUNGS:
        y = y_of(n)
        c.tick((x, y), direction=(1, 0), length=4.0, color="ink")
        c.text((x - 0.2, y), f"{n:+d}", pos="left", size="footnotesize", color="ink")
        c.text((x + 0.3, y), formula, pos="right", size="footnotesize", color="ink", math=True)
        c.text((x + 1.55, y), name, pos="right", size="footnotesize", color="mutedtext")

    # the two directions
    c.arrow((0.7, y_of(-3)), (0.7, y_of(3)), color="accent", width=1.2)
    c.text((0.7, y_of(0)), "oxidation", pos="left", size="footnotesize", color="accent")
    c.text((0.7, y_of(0) - 0.35), "number rises", pos="left", size="footnotesize", color="mutedtext")
    c.arrow((5.9, y_of(3)), (5.9, y_of(-3)), color="muted", width=1.2)
    c.text((5.9, y_of(0)), "reduction", pos="right", size="footnotesize", color="ink")
    c.text((5.9, y_of(0) - 0.35), "number falls", pos="right", size="footnotesize", color="mutedtext")
