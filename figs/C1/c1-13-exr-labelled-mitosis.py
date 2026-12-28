"""C1, Chapter 13, fig:exr-labelled-mitosis. For the exercise exr:label-figure: a metaphase animal cell with five
parts marked A to E, no answers printed. A points to a pole, B to a pole-to-kinetochore fibre, C to the kinetochore,
D to a paired X chromosome, E to the line of the metaphase plate. A drawing of our own, schematic, not to scale."""

from _c1_kit import inches
from bhb.figlib import figure
from _c1_13 import fibre, lead, pole, stage


CODE = "C1"


@figure("c1-13-exr-labelled-mitosis", size=(3.74, 2.55),
        alt="A metaphase animal cell with two poles and three chromosomes in a row across the middle, each a paired X "
            "with a small plate at its centromere. Five letters A to E point to parts with leader lines but no names: "
            "A to a pole, B to a fibre running from a pole to a chromosome, C to the plate where the fibre attaches, "
            "D to a paired X chromosome, E to the vertical line along which the chromosomes are placed.")
def exr_labelled_mitosis(c):
    inches(c, 3.74, 2.55)
    m, r = (1.8, 1.24), 0.98
    c.segment((m[0], 0.02), (m[0], 2.4), color="ink", width=0.9, dash="dashed")
    stage(c, m, r, "meta")
    c.segment((m[0], m[1] + 0.83 * r), (m[0], m[1] + r), color="ink", width=0.9, dash="dashed")
    c.segment((m[0], m[1] - 0.92 * r), (m[0], m[1] - r), color="ink", width=0.9, dash="dashed")
    for p, words, q in (((0.4, 1.7), "A", (m[0] - 0.8 * r, m[1] + 0.05)), ((0.5, 2.15), "B", (m[0] - 0.4 * r, m[1] + 0.27 * r)),
                        ((3.1, 0.35), "C", (m[0] + 0.13 * r, m[1] - 0.43 * r)), ((3.1, 2.15), "D", (m[0] + 0.12 * r, m[1] + 0.68 * r)),
                        ((2.3, 0.08), "E", (m[0] + 0.02, 0.08))):
        lead(c, p, q)
        c.text(p, words, pos="left" if p[0] < m[0] else "right", gap=1.5)
