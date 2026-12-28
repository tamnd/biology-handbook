"""F1, Chapter 14, fig:people-wild. The mammals of the Earth weighed in carbon: livestock, people and wild mammals

on one linear scale, so the contest can be read at a glance. People outweigh wild mammals by about ten to one, and
livestock by more still. Figures from Bar-On, Phillips and Milo [baron2018].
"""

from _f1_14 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

BARS = [
    ("livestock", 0.1, "0.1", 0.78),
    ("people", 0.06, "0.06", 0.5),
    ("wild mammals", 0.007, "0.007", 0.15),
]


@figure("f1-14-people-wild", size=(w(0.85), 2.3), aspect="auto",
        alt="Three bars on one scale of carbon mass. The longest, livestock, reaches about 0.1 gigatonnes. The"
            " next, people, reaches about 0.06. The third, wild mammals, is a short stub at about 0.007, about a"
            " tenth of the human bar and a fifteenth of the livestock bar. The picture shows people outweighing"
            " wild mammals by about ten to one and livestock outweighing them by more still.")
def people_wild(c):
    x0, x1 = 20, 92
    ybase = 8
    scale = (x1 - x0) / 0.11
    for i, (name, value, label, k) in enumerate(BARS):
        y = 52 - i * 15
        xb = x0 + scale * value
        c.rounded_rect(x0, y - 4.5, xb, y + 4.5, 1.0, color="ink", width=1.1, fill=tint("ink", k))
        c.text((x0 - 2, y), name, pos="left", size="footnotesize")
        c.text((xb + 1.5, y), label + " Gt C", pos="right", size="footnotesize", color="mutedtext")
    c.segment((x0, ybase), (x1, ybase), color="ink", width=1.0)
    for v in (0.0, 0.05, 0.1):
        x = x0 + scale * v
        c.tick((x, ybase), (0, -1), length=2.2)
        c.text((x, ybase - 3), f"{v:g}", pos="below", size="footnotesize", color="mutedtext")
    c.text(((x0 + x1) / 2, ybase - 9), "biomass, gigatonnes of carbon", pos="below", size="footnotesize",
           color="mutedtext")
