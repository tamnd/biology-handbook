"""F11, Chapter 9, fig:f11-09-field-ethics-across-scales. A changed gene climbs six steps, with a question on each."""

from _f11_09 import CODE, globe, house, inch, insect, mid, plant, w, words  # noqa: F401
from bhb.figlib import figure, tint

STEPS = [(("the gene",), ("who", "owns it?")), (("the plant", "or animal"), ("is it", "well?")),
         (("the field", "or herd"), ("who", "earns?")), (("the wild", "population"), ("does it", "spread?")),
         (("the village",), ("who says", "yes?")), (("the world",), ("who makes", "the rules?"))]
WIDE, RISE = 5.29 / 6, 0.21


@figure("f11-09-field-ethics-across-scales", size=(w(1), 2.75), aspect="equal",
        alt="A stair of six steps going up from left to right, each with a small drawing, a name and a question. The gene, a "
            "double line with rungs: who owns it? The plant or animal, a leaf: is it well? The field or herd, rows of plants: "
            "who earns? The wild population, three insects: does it spread? The village, two houses: who says yes? The world, "
            "a ring: who makes the rules? An arrow along the stair reads: harder to call back.")
def across_scales(c):
    inch(c)
    tops = []
    for k, (name, ask) in enumerate(STEPS):
        x, top = WIDE * k, 0.92 + RISE * k
        c.path([(x, 0), (x + WIDE, 0), (x + WIDE, top), (x, top)], closed=True, color="ink", width=1.0,
               fill=tint("ink", 0.96 - 0.03 * k))
        mid(c, x + WIDE / 2, top - 0.22, name)
        mid(c, x + WIDE / 2, top - 0.64, ask, color="mutedtext")
        tops.append((x + WIDE / 2, top + 0.02))
    x, y = tops[0]                                             # a double line with rungs
    for d in (-0.06, 0.06):
        c.segment((x + d, y + 0.02), (x + d, y + 0.42), color="ink", width=1.4)
    for i in range(5):
        c.segment((x - 0.06, y + 0.06 + 0.08 * i), (x + 0.06, y + 0.06 + 0.08 * i), color="series3" if i == 2 else "muted",
                  width=2.4 if i == 2 else 1.0)
    x, y = tops[1]                                             # a leaf
    c.spline([(x, y + 0.02), (x - 0.13, y + 0.16), (x - 0.08, y + 0.33), (x + 0.03, y + 0.44), (x + 0.12, y + 0.28),
              (x + 0.1, y + 0.12)], closed=True, color="ink", width=0.9, fill=tint("series3", 0.4))
    c.segment((x, y - 0.01), (x + 0.02, y + 0.36), color="ink", width=0.8)
    x, y = tops[2]                                             # rows of plants
    for j in range(2):
        for i in range(3 + j):
            plant(c, x + (i - (2 + j) / 2) * 0.2, y + 0.17 * (1 - j), 0.5)
    x, y = tops[3]
    for dx, dy in ((-0.2, 0.14), (0.16, 0.12), (-0.02, 0.35)):
        insect(c, x + dx, y + dy, 0.85)
    x, y = tops[4]
    house(c, x - 0.19, y - 0.01, 0.95)
    house(c, x + 0.19, y - 0.01, 0.95)
    x, y = tops[5]
    globe(c, x, y + 0.22, 0.2)
    c.arrow((0.15, 1.56), (4.3, 2.56), color="ink", width=1.4)
    words(c, 0.6, 2.35, "harder to call back")
