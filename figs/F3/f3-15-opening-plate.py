"""F3, Chapter 15, fig:opening-plate. Four families, one plan: small units join by losing water."""

import math

from _f3_15 import w
from bhb.figlib import figure

ALT = "A plate in four rows, one for each family of the molecules of life. Each row shows a small unit on the left, a reaction arrow in the middle that loses a water molecule, and a chain of the units on the right. Row one, carbohydrates: a sugar ring joins to a second sugar ring through an oxygen, water leaves, and a long chain of rings is drawn as starch. Row two, lipids: a fatty acid and an alcohol join to an ester, water leaves, and three fatty acids on a glycerol are drawn as a fat. Row three, proteins: two amino acids join at a carbon-to-nitrogen bond, water leaves, and a chain of amino acids is drawn as a protein. Row four, nucleic acids: two nucleotides join through a phosphate, water leaves, and a chain is drawn as a strand of DNA. A caption reads four families, one plan: small units join by losing water, and water cuts them apart."


def ring(c, cx, cy, r=0.16, color="ink"):
    pts = [(cx + r * math.cos(math.radians(90 + 60 * k)), cy + r * math.sin(math.radians(90 + 60 * k)))
           for k in range(6)]
    c.polygon(pts, color=color, width=0.8)


@figure("f3-15-opening-plate", size=(w(1.0), 3.4), aspect="auto", alt=ALT)
def opening_plate(c):
    rows = [
        ("carbohydrates", "starch"),
        ("lipids", "a fat"),
        ("proteins", "a protein"),
        ("nucleic acids", "a strand of DNA"),
    ]
    top = 4.4
    rowh = 1.0
    for i, (fam, chain) in enumerate(rows):
        y = top - i * rowh
        c.text((0.9, y + 0.42), fam, pos="center", size="scriptsize", color="ink")
        # unit on the left
        if i == 0:
            ring(c, 0.7, y)
            ring(c, 1.1, y)
            c.label((0.9, y + 0.02), r"\mathrm{O}", pos="center", size="scriptsize", color="accent")
        elif i == 1:
            c.spline([(0.5, y), (0.65, y + 0.1), (0.8, y - 0.1), (0.95, y + 0.1)], color="ink", width=0.8)
            c.circle((1.15, y), 0.08, color="accent", width=0.7)
        elif i == 2:
            c.label((0.7, y), r"\mathrm{C}", pos="center", size="scriptsize", color="ink")
            c.segment((0.8, y), (1.0, y), color="accent", width=0.8)
            c.label((1.1, y), r"\mathrm{N}", pos="center", size="scriptsize", color="accent")
        else:
            c.circle((0.7, y), 0.1, color="accent", width=0.7, fill="white")
            c.label((0.7, y), r"\mathrm{P}", pos="center", size="scriptsize", color="accent")
            c.segment((0.8, y), (1.0, y), color="ink", width=0.7)
            ring(c, 1.15, y, r=0.12)
        # arrow in the middle, water leaving
        c.arrow((1.7, y), (3.1, y), color="ink", width=0.9)
        c.label((2.4, y + 0.26), r"\mathrm{H_2O}", pos="center", size="scriptsize", color="accent")
        c.text((2.4, y - 0.28), "lose water", pos="center", size="scriptsize", color="mutedtext")
        # chain on the right
        if i == 0:
            for k in range(6):
                ring(c, 3.5 + 0.35 * k, y + 0.08 * ((-1) ** k), r=0.12)
        elif i == 1:
            for k in range(3):
                yy = y + 0.2 - 0.2 * k
                c.segment((3.5, yy), (3.75, yy), color="accent", width=0.9)
                c.spline([(3.75, yy), (3.95, yy + 0.08), (4.15, yy - 0.08), (4.4, yy + 0.08)],
                         color="ink", width=0.7)
            c.segment((3.5, y + 0.2), (3.5, y - 0.2), color="ink", width=0.8)
        elif i == 2:
            xs = [3.5 + 0.4 * k for k in range(6)]
            c.polyline([(x, y + 0.08 * ((-1) ** k)) for k, x in enumerate(xs)], color="ink", width=0.8)
            for k, x in enumerate(xs):
                c.point((x, y + 0.08 * ((-1) ** k)), color="accent", r=1.3)
        else:
            for k in range(4):
                yy = y + 0.3 - 0.2 * k
                c.circle((3.5, yy), 0.07, color="accent", width=0.6, fill="white")
                ring(c, 3.75, yy, r=0.1)
                c.segment((3.5, yy), (3.5, yy - 0.2), color="ink", width=0.7) if k < 3 else None
        c.text((4.6, y), chain, pos="center", size="scriptsize", color="ink")
    c.text((2.9, 0.4),
           "four families, one plan: small units join by losing water, and water cuts them apart",
           pos="center", size="footnotesize", color="mutedtext")
