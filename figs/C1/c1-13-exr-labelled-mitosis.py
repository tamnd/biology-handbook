"""C1, Chapter 13, fig:exr-labelled-mitosis. For the exercise exr:label-figure: a metaphase animal cell with five
parts marked A to E, no answers printed. A points to a pole, B to a pole-to-kinetochore fibre, C to the kinetochore,
D to a paired X chromosome, E to the line of the metaphase plate. A drawing of our own, schematic, not to scale."""

from bhb.figlib import figure, tint

from _c1_13 import CYTO, chromo_x, fibre, pole

CODE = "C1"

LP, RP = (-2.6, 0), (2.6, 0)
YS = (1.0, 0.0, -1.0)


@figure("c1-13-exr-labelled-mitosis", size=(3.7, 2.8),
        alt="A metaphase animal cell with two poles and three chromosomes in a row across the middle, each a paired X "
            "with a small plate at its centromere. Five letters A to E point to parts with leader lines but no names: "
            "A to a pole, B to a fibre running from a pole to a chromosome, C to the plate where the fibre attaches, "
            "D to a paired X chromosome, E to the vertical line along which the chromosomes are placed.")
def exr_labelled_mitosis(c):
    c.circle((0, 0), 2.1, color="ink", width=1.3, fill=tint(CYTO, 0.85))

    # the metaphase plate line
    c.segment((0, -1.5), (0, 1.5), color="muted", width=0.8, dash="dashed")

    for y in YS:
        fibre(c, LP, (-0.15, y), width=0.8)
        fibre(c, RP, (0.15, y), width=0.8)
    for y in YS:
        chromo_x(c, (0, y), h=0.32, spread=0.16, width=2.6, plate=True)

    pole(c, LP, reach=0.4)
    pole(c, RP, reach=0.4)

    # the letters A to E with leader lines, no answers
    lead = (
        ("A", (-2.6, 0.0), (-2.9, 0.7)),     # a pole
        ("B", (-1.3, 0.5), (-1.7, 1.3)),     # a pole-to-kinetochore fibre
        ("C", (0.0, 0.0), (1.0, 0.75)),      # the kinetochore (plate)
        ("D", (0.15, -1.0), (1.2, -1.1)),    # a paired X chromosome
        ("E", (0.0, -1.5), (0.0, -1.95)),    # the metaphase plate line
    )
    for letter, tip, pos in lead:
        c.arrow(pos, tip, color="ink", width=0.8)
        c.text(pos, letter, pos="center", color="ink")
