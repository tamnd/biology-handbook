"""M2, Chapter 16, fig:m2-16-one-path-three-blocks. The way of phenylalanine, and three steps that can be missing."""

from _m2_16 import bar, bend, inch, lines, molecule
from bhb.figlib import figure

B = 0.17


def number(c, p, n):
    c.circle(p, 0.1, n=32, fill="accent", color="accent", width=0.6, layer=7)
    c.label(p, f"{n}", pos="center", color="white")


@figure(
    "m2-16-one-path-three-blocks",
    size=(5.35, 3.45),
    alt=(
        "Three structures in a row, joined by arrows: phenylalanine, tyrosine, homogentisate. Protein stands above phenylalanine,"
        " with an arrow each way. Bar 1 stops the step from phenylalanine to tyrosine, and a thin arrow leads down from"
        " phenylalanine to phenylpyruvate and out in the urine. Bar 2 stops the way from tyrosine down to the pigment melanin. Bar 3"
        " stops the way from homogentisate down to fumarate and acetoacetate, which enter the citric acid cycle."
    ))
def paths(c):
    inch(c)
    y = 2.1
    a, b, h = 0.42, 2.35, 4.25
    for x, name, dy in ((a, "phenylalanine", 0), (b, "tyrosine", 0), (h, "homogentisate", 0)):
        molecule(c, (x, y + dy), name, b=B)
    c.text((a + 0.3, y + 0.55), "phenylalanine")
    c.text((b + 0.3, y + 0.55), "tyrosine")
    c.text((h + 0.3, y + 0.55), "homogentisate")
    c.arrow((1.36, y), (1.9, y), width=1.3)
    bar(c, (1.6, y))
    number(c, (1.6, y + 0.26), 1)
    c.arrow((3.3, y), (3.88, y), width=1.3)
    lines(c, (3.56, y - 0.2), "2 steps", color="muted")
    lines(c, (a + 0.3, 3.12), "protein")
    c.arrow((a + 0.2, 2.98), (a + 0.2, 2.76), width=1.1)
    c.arrow((a + 0.4, 2.76), (a + 0.4, 2.98), width=1.1, dash="densely dashed")
    # the side way
    c.arrow((a, 1.7), (a, 1.02), color="accent", width=1.1)
    molecule(c, (a, 0.62), "phenylpyruvate", b=B, base="accent")
    lines(c, (a + 0.3, 0.02), "phenylpyruvate,|out with the urine", color="accent")
    # melanin
    c.arrow((b, 1.7), (b, 0.98), width=1.3)
    bar(c, (b, 1.4), angle=0)
    number(c, (b + 0.27, 1.4), 2)
    for k, (u, v) in enumerate(((0, 0), (0.17, 0.06), (0.33, -0.02), (0.08, -0.13), (0.25, -0.15))):
        c.circle((b - 0.16 + u, 0.72 + v), 0.085 + 0.008 * (k % 2), n=24, fill="#3B2A20", color="#241812", width=0.6)
    lines(c, (b, 0.31), "melanin, the pigment|of skin and hair")
    # the end of the ring
    c.arrow((h, 1.62), (h, 0.98), width=1.3)
    bar(c, (h, 1.34), angle=0)
    number(c, (h + 0.27, 1.34), 3)
    lines(c, (h, 0.77), "fumarate|and acetoacetate")
    bend(c, (h + 0.1, 0.58), (h + 0.1, 0.24), 0.0, width=1.1)
    lines(c, (h, 0.1), "carbon dioxide")
