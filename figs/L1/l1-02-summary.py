"""L1, Chapter 2, fig:l1-02-summary. The chapter in three pictures: air that rises at the equator and sinks near 30 degrees,
the two sides of a mountain, and the biomes on the axes of temperature and rain. Not to scale."""

from _l1_02 import AIR, CODE, DARK, GROUP, SAND, SOIL, cloud, conifer, rect, sun, tree, tuft, w  # noqa: F401
from bhb.figlib import figure


@figure("l1-02-summary", size=(w(1), 2.15), panels=3, cols=3, aspect="equal", share=True,
        alt="Three panels. Panel a: a cloud with rain at the equator, and an arrow that goes up, across and down"
            " to dry ground at 30 degrees. Panel b: wind climbs a mountain with rain and trees on its first side"
            " and goes down to grass on the other. Panel c: numbered cells for the biomes between temperature and"
            " rain.")
def summary(a, b, c):
    for p in (a, b, c):
        p.view(0, 1.66, 0, 1.62)
    for p in (a, b):
        rect(p, 0.03, 0.24, 1.63, 0.34, fill=SAND, color=None)
    a.segment((0.03, 0.34), (1.63, 0.34), color="ink", width=0.9)
    tree(a, 0.20, 0.34, 0.30, crown=0.09, width=0.6)
    tree(a, 0.52, 0.34, 0.26, crown=0.08, width=0.6)
    cloud(a, 0.36, 0.92, s=0.22, rain=4, fall=0.18)
    tuft(a, 1.46, 0.34, s=0.09)
    a.spline([(0.36, 1.16), (0.42, 1.32), (0.62, 1.42), (0.95, 1.43), (1.25, 1.38), (1.38, 1.20), (1.38, 0.90), (1.38, 0.55)],
             color="accent", width=1.6, arrow="->")
    a.label((0.20, 0.24), r"0^\circ", pos="below", gap=2)
    a.label((1.42, 0.24), r"30^\circ", pos="below", gap=2)
    a.caption = "rising, sinking"
    b.polygon([(0.03, 0.34), (0.25, 0.36), (0.50, 0.60), (0.80, 0.98), (1.05, 0.70), (1.35, 0.42), (1.63, 0.34)], fill=SOIL,
              color="ink", width=0.9)
    cloud(b, 0.55, 1.18, s=0.20, rain=4, fall=0.18)
    conifer(b, 0.24, 0.36, 0.20)
    conifer(b, 0.42, 0.51, 0.20)
    for x, y in ((1.26, 0.50), (1.40, 0.40), (1.54, 0.36)):
        tuft(b, x, y, s=0.09)
    b.path([(0.05, 0.86), (0.28, 1.02)], color="accent", width=1.5, arrow="->")
    b.path([(1.02, 1.02), (1.42, 0.68)], color="accent", width=1.5, arrow="->")
    b.text((0.36, 0.24), "wet side", pos="below", gap=3)
    b.text((1.24, 0.24), "dry side", pos="below", gap=3)
    b.caption = "a rain shadow"
    for i, j, k in ((0, 0, 9), (1, 0, 6), (2, 0, 4), (3, 0, 4), (1, 1, 8), (2, 1, 7), (3, 1, 3), (3, 2, 2), (3, 3, 1)):
        x, y = 0.28 + 0.31 * i, 0.34 + 0.24 * j
        rect(c, x, y, x + 0.31, y + 0.24, fill=GROUP[k], color="white", width=0.7)
        c.label((x + 0.155, y + 0.12), str(k), pos="center", color="white" if k in DARK else "ink")
    c.path([(0.25, 0.32), (1.60, 0.32)], color="ink", width=0.9, arrow="->")
    c.path([(0.25, 0.32), (0.25, 1.40)], color="ink", width=0.9, arrow="->")
    c.text((0.25, 1.40), "rain", pos="above", gap=2)
    c.text((0.90, 0.32), "temperature", pos="below", gap=4)
    c.caption = "two axes"
