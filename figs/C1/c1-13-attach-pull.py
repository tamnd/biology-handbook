"""C1, Chapter 13, fig:attach-pull. One chromosome caught by the spindle, in three panels. First, probe fibres from
both poles grow and shrink near it with nothing caught. Then each sister is caught by a fibre from a different pole and
the chromosome is pulled taut. Then the glue at the centromere is cut and the two single rods slide to opposite poles.
This is why the sisters part to opposite ends. A drawing of our own, schematic, not to scale."""

from bhb.figlib import figure

from _c1_13 import FOLLOW, chromo_rod, chromo_x, fibre, pole

CODE = "C1"

LP, RP = (-1.7, 0), (1.7, 0)


@figure("c1-13-attach-pull", size=(4.5, 2.0), panels=3,
        alt="Three panels of one chromosome, a joined X. Panel 1: ragged probe fibres from the left and right poles "
            "reach near it but none has caught it, with a question mark above. Panel 2: the left sister is caught by a "
            "fibre from the left pole and the right sister by a fibre from the right pole, and the chromosome is "
            "pulled taut between them. Panel 3: the glue at the centromere is cut and the two single rods slide along "
            "the fibres toward opposite poles.")
def attach_pull(p1, p2, p3):
    for k, c in enumerate((p1, p2, p3), start=1):
        c.label((0, 1.75), str(k), pos="above")
        pole(c, LP, reach=0.3)
        pole(c, RP, reach=0.3)

    # 1 probe fibres, nothing caught
    for dy in (-0.25, 0.25):
        fibre(p1, LP, (-0.55, dy), ragged=True)
        fibre(p1, RP, (0.55, dy), ragged=True)
    chromo_x(p1, (0, 0), h=0.4, spread=0.18, color=FOLLOW, width=2.8, plate=True)
    p1.text((0, 1.0), "?", pos="center", color="muted")
    p1.caption = "probing"

    # 2 each sister caught, chromosome taut
    fibre(p2, LP, (-0.2, 0), width=0.9)
    fibre(p2, RP, (0.2, 0), width=0.9)
    chromo_x(p2, (0, 0), h=0.4, spread=0.3, color=FOLLOW, width=2.8, plate=True)
    p2.caption = "caught, pulled taut"

    # 3 glue cut, the two rods slide to opposite poles
    fibre(p3, LP, (-0.75, 0), width=0.9)
    fibre(p3, RP, (0.75, 0), width=0.9)
    chromo_rod(p3, (-0.75, 0), h=0.4, color=FOLLOW, width=2.8)
    chromo_rod(p3, (0.75, 0), h=0.4, color=FOLLOW, width=2.8)
    p3.arrow((-0.55, 0.0), (-1.1, 0.0), color="muted", width=0.8)
    p3.arrow((0.55, 0.0), (1.1, 0.0), color="muted", width=0.8)
    p3.caption = "sisters part"
