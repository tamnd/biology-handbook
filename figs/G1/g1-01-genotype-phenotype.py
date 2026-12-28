"""G1, Chapter 1, fig:genotype-phenotype. Two plants of one pure line carry the same genotype, drawn as the same tag.

Grown in rich and in poor conditions they bear large and small beans: one genotype, two phenotypes.
"""

import math

from _g1_01 import CODE, bean, plant, tag, w  # noqa: F401
from bhb.figlib import figure, tint


def sun(c, x, y, r=0.16):
    c.circle((x, y), r, color="ink", width=1.0, fill=tint("ink", 0.8))
    for a in (0, 45, 90, 135, 180, 225, 270, 315):
        dx, dy = math.cos(math.radians(a)), math.sin(math.radians(a))
        c.segment((x + 1.4 * r * dx, y + 1.4 * r * dy), (x + 2.0 * r * dx, y + 2.0 * r * dy),
                  color="ink", width=0.7)


def watering_can(c, x, y):
    c.rounded_rect(x - 0.18, y - 0.14, x + 0.14, y + 0.12, 0.05, color="ink", width=1.0)
    c.segment((x + 0.14, y + 0.08), (x + 0.34, y + 0.2), color="ink", width=1.0)
    c.segment((x - 0.12, y + 0.12), (x - 0.02, y + 0.26), color="ink", width=1.0)
    for dx in (0.26, 0.32, 0.38):
        c.segment((x + dx, y + 0.1), (x + dx, y - 0.06), color="muted", width=0.6)


PLANTS = [(2.8, "rich, watered soil", 0.68, 0.3, True), (7.2, "poor, dry soil", 0.36, 0.3, False)]


@figure("g1-01-genotype-phenotype", size=(w(0.9), 2.9), aspect="equal",
        alt="Two bean plants side by side, both labelled same genotype with a small matching tag drawn inside each."
            " The left plant grows in rich, watered soil and bears large beans; the right plant grows in poor, dry"
            " soil and bears small beans. Below each, a label reads phenotype, with the bean sizes shown. A caption"
            " strip says genotype plus environment gives phenotype. An arrow from the tag and an arrow from a small"
            " sun-and-watering-can icon meet at the beans.")
def genotype_phenotype(c):
    c.text((5.0, 5.4), "same genotype", pos="center", size="footnotesize")
    for x, soil, length, shade, watered in PLANTS:
        c.segment((5.0, 5.2), (x, 4.25), color="light", width=0.6)
        plant(c, x, 2.6, colour="ink", filled=True, h=0.9)
        tag(c, x, 3.2, s=0.15)
        # conditions icon, outer side of each plant
        ix = x - 1.5 if x < 5 else x + 1.5
        sun(c, ix, 4.3)
        if watered:
            watering_can(c, ix + 0.6, 4.2)
        c.text((ix, 4.7), soil, pos="above", size="footnotesize", color="mutedtext")
        # arrows: from the genotype tag and from the conditions, meeting at the beans
        c.arrow((x, 2.5), (x, 1.75), color="muted", width=0.9)
        side = -1 if x < 5 else 1
        c.arrow((ix, 3.9), (x + side * 0.4, 1.75), color="muted", width=0.9)
        for dx in (-0.5, 0.0, 0.5):
            bean(c, x + dx * (length + 0.1), 1.4, length=length, height=length * 0.5, fill=tint("ink", shade))
        c.text((x, 0.75), "phenotype", pos="below", size="footnotesize")
    c.text((5.0, -0.05), "genotype + environment gives phenotype", pos="below", size="footnotesize",
           color="mutedtext")
