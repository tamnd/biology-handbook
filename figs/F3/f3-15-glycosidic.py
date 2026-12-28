"""F3, Chapter 15, fig:f3-15-glycosidic. Two glucose units join through an oxygen; starch coils and cellulose lies
straight."""

import numpy as np
from _f3_15 import along, ring, sugar
from _f3_kit import CODE, both, f, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-15-glycosidic", size=(5.29, 3.5),
        alt="Two drawings, one above the other. The top drawing: two glucose rings side by side, the left one"
            " with the O H on its anomeric carbon marked, the right one offering the hydroxyl of its fourth"
            " carbon. A double arrow, labelled condensation, lose water to the right and hydrolysis, add water to"
            " the left, leads to a molecule of two sugars with a water molecule beside it; the bridging oxygen"
            " between the rings is labelled the glycosidic bond, an acetal. The bottom drawing: chains of glucose"
            " rings. On the left, one chain drawn as a loose coil, labelled starch, bonds a human enzyme can cut."
            " On the right, three straight chains packed side by side, labelled cellulose, bonds a human enzyme"
            " cannot cut. A caption reads the same sugar and the same kind of bond, set two ways.")
def draw_glycosidic(c):
    inch(c)
    y = 0.9
    sugar(c, (0.45, y), hi="O1 C1-O1")
    c.label((1.03, y), "+", pos="center")
    sugar(c, (1.55, y), hi="O4 C4-O4")
    both(c, 2.12, 3.1, y, "condensation:|lose water", "hydrolysis:|add water")
    m = sugar(c, (3.6, y), one="")
    n = sugar(c, (4.6, y), one="down", four=False)
    o = np.array([4.1, y - 0.33])
    c.label(o, f("O"), pos="center", color="accent")
    for q in (m["C1"], n["C4"]):
        d = (q - o) / np.linalg.norm(q - o)
        c.segment(q, o + 0.085 * d, color="accent", width=1.1)
    c.text((3.85, y - 0.7), "the glycosidic bond, an acetal", pos="center", color="accent")
    c.label((4.98, y + 0.02 - 0.72), r"+\," + f("H2O"), pos="center", color="water")
    c.segment((0.1, -0.02), (5.15, -0.02), color="muted", width=0.7)
    t = np.linspace(0, 2 * np.pi * 3.5, 800)
    x = 0.32 + 1.75 * t / t[-1] - 0.03 * np.sin(t)
    z = -0.55 + 0.24 * np.cos(t)
    q = along(np.stack([x, z], axis=1), 0.2)
    c.polyline([(a, b) for a, b in zip(x[::8], z[::8], strict=True)], color="accent", width=1.2)
    for p in q:
        ring(c, p, 0.075)
    for k in range(3):
        yy = -0.33 - 0.22 * k
        c.segment((2.95, yy), (5.15, yy), color="accent", width=1.2)
        for i in range(9):
            ring(c, (3.08 + 0.245 * i, yy), 0.085)
    lines(c, (1.2, -0.98), "starch: a loose coil,|bonds a human enzyme can cut", pos="below", gap=0)
    lines(c, (4.05, -0.98), "cellulose: straight chains side by side,|bonds a human enzyme cannot cut", pos="below", gap=0)
    c.text((2.62, -1.52), "the same sugar and the same kind of bond, set two ways", pos="center", color="muted")
