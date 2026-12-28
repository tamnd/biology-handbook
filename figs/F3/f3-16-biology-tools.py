"""F3, Chapter 16, fig:f3-16-biology-tools. A protein cut into peptides and weighed, and the small molecules of a
cell separated and weighed."""

import math

import numpy as np
from _f3_16 import MASS, axis, column, scale, sticks
from _f3_kit import CODE, card, inch  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-16-biology-tools",
    size=(5.02, 2.9),
    alt="Two panels. The left panel, labelled name a protein, shows a long chain of beads with cut marks,"
    " then the four short peptides it is cut into, then a row of four lines on a mass over charge axis,"
    " one line for each peptide, labelled the set of masses is a fingerprint. The right panel, labelled"
    " name a metabolite, shows a cell full of many small molecules, an arrow to a column that separates"
    " them into bands, and below it a row of peaks over time, each to be weighed, labelled thousands of"
    " small molecules. A caption reads the same tools scale up, to a protein and to a whole cell.")
def biology_tools(c):
    inch(c)
    for x, title in ((1.2, "name a protein"), (3.75, "name a metabolite")):
        card(c, x - 1.2, -1.15, x + 1.2, 1.25)
        c.text((x, 1.11), title, pos="center", color="accent")

    def beads(x, y, n, color="protein", r=0.045):
        c.segment((x, y), (x + 0.1 * (n - 1), y), width=1.2)
        for i in range(n):
            c.circle((x + 0.1 * i, y), r, fill=tint(color, 0.5), color="ink", width=0.7)

    beads(0.25, 0.8, 20)
    for i in (5, 9, 14):
        c.segment((0.2 + 0.1 * i, 0.9), (0.2 + 0.1 * i, 0.7), color="accent", width=1.4)
    c.arrow((1.2, 0.62), (1.2, 0.4), color="muted", width=1.0)
    c.text((1.28, 0.51), "cut into peptides", pos="right", gap=0, color="muted")
    x = 0.18
    for n in (5, 4, 5, 6):
        beads(x, 0.24, n)
        x += 0.1 * n + 0.03
    c.arrow((1.2, 0.08), (1.2, -0.14), color="muted", width=1.0)
    c.text((1.28, -0.03), "weigh each one", pos="right", gap=0, color="muted")
    at = scale(0.2, 2.2, 0, 10)
    axis(c, 0.2, 2.2, -0.68, label=MASS, low=0.05)
    sticks(c, at, -0.68, 0.46, ((2.2, 62), (4.1, 100), (4.9, 48), (7.6, 80)))
    c.text((1.2, -1.0), "the set of masses is a fingerprint", pos="center")
    o = np.array([2.98, 0.62])
    c.path(
        [
            o + 0.32 * np.array([math.cos(a) * (1 + 0.07 * math.sin(3 * a)), 0.85 * math.sin(a)])
            for a in np.linspace(0, 2 * np.pi, 60)
        ],
        closed=True,
        fill=tint("membrane", 0.8),
        color="ink",
        width=1.1,
    )
    np.random.default_rng(4)
    spots = [
        (-0.17, 0.08),
        (-0.05, 0.16),
        (0.1, 0.12),
        (0.19, 0.0),
        (0.08, -0.08),
        (-0.06, -0.02),
        (-0.18, -0.08),
        (-0.04, -0.17),
        (0.13, -0.17),
    ]
    for i, q in enumerate(spots):
        c.point(o + q, color=("accent", "dna", "plastid")[i % 3], r=1.9)
    c.arrow((3.38, 0.62), (3.62, 0.62), color="muted", width=1.0)
    column(c, (3.8, 0.32), 0.2, 0.62, bands=((0.78, "accent"), (0.5, "dna"), (0.2, "plastid")), thick=0.07)
    c.text((4.0, 0.62), "separate", pos="right", gap=0, color="muted")
    c.arrow((3.8, 0.17), (3.8, -0.09), color="muted", width=1.0)
    c.text((3.88, 0.04), "weigh each peak", pos="right", gap=0, color="muted")
    axis(c, 2.75, 4.75, -0.68, label=r"$\text{time}$", low=0.05)
    t = np.linspace(2.75, 4.75, 500)
    peak = ((3.0, 0.5), (3.2, 0.9), (3.45, 0.35), (3.62, 0.7), (3.95, 1.0), (4.15, 0.45), (4.45, 0.75))
    c.curve(
        [(a, -0.67 + 0.44 * sum(h * math.exp(-(((a - q) / 0.035) ** 2)) for q, h in peak)) for a in t],
        color="ink",
        width=1.1,
    )
    c.text((3.75, -1.0), "thousands of small molecules", pos="center")
    c.text((2.48, -1.32), "the same tools scale up, to a protein and to a whole cell", pos="center", color="muted")
