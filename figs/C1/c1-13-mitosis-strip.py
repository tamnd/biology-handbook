"""C1, Chapter 13, fig:mitosis-strip. The five steps of mitosis in one round animal cell, matching the five steps of
mech:mitosis, so PANELS = 5. Three chromosomes, one in the rust-red accent to follow from a joined X in panel 1 to one
single rod at each pole in panel 4. A drawing of our own, schematic, not to scale."""

from bhb.figlib import figure

from _c1_13 import CYTO, ENVELOPE, FOLLOW, chromo_rod, chromo_x, fibre, pole
from bhb.figlib import tint

CODE = "C1"

PANELS = 5

RC = 1.5          # the radius of the cell
LP, RP = (-1.3, 0), (1.3, 0)   # the two poles, left and right


def cell(c):
    c.circle((0, 0), RC, color="ink", width=1.3, fill=tint(CYTO, 0.85))


def smallx(c, cen, accent=False):
    chromo_x(c, cen, h=0.3, spread=0.13, color=FOLLOW if accent else "dna", width=2.4, plate=True)


def smallrod(c, cen, accent=False):
    chromo_rod(c, cen, h=0.26, color=FOLLOW if accent else "dna", width=2.4)


@figure("c1-13-mitosis-strip", size=(5.3, 1.9), panels=5,
        alt="Five panels of one round animal cell through mitosis. Panel 1 prophase: an intact nuclear membrane holds "
            "three paired X chromosomes, with two star-shaped centrosomes just inside the cell sending out fibres. "
            "Panel 2 prometaphase: the nuclear membrane is gone and fibres from the two poles reach in and touch the "
            "chromosomes. Panel 3 metaphase: the three chromosomes line up in one row across the middle, each held by "
            "fibres to both poles. Panel 4 anaphase: every X has split into two single rods, three moving to each "
            "pole. Panel 5 telophase: two groups of three rods sit at the ends, each wrapped in a new membrane. One "
            "chromosome is drawn in rust red throughout, a joined X in panel 1 and one rod at each pole by panel 4.")
def mitosis_strip(p1, p2, p3, p4, p5):
    for k, c in enumerate((p1, p2, p3, p4, p5), start=1):
        c.label((0, 2.05), str(k), pos="above")

    # 1 prophase
    cell(p1)
    p1.circle((0, 0), 0.92, color=ENVELOPE, width=1.3, fill=tint(ENVELOPE, 0.9))
    smallx(p1, (-0.38, -0.08), accent=True)
    smallx(p1, (0.34, 0.26))
    smallx(p1, (0.14, -0.46))
    for px in (-1.1, 1.1):
        pole(p1, (px, 0), reach=0.3)
        for dy in (-0.2, 0.2):
            fibre(p1, (px, dy), (px * 0.3, dy), ragged=True)
    p1.caption = "prophase"

    # 2 prometaphase
    cell(p2)
    pole(p2, LP, reach=0.3)
    pole(p2, RP, reach=0.3)
    spots = [((-0.3, 0.32), True), ((0.42, -0.18), False), ((-0.06, -0.52), False)]
    for cen, acc in spots:
        smallx(p2, cen, accent=acc)
        fibre(p2, LP, cen)
        fibre(p2, RP, cen)
    p2.caption = "prometaphase"

    # 3 metaphase
    cell(p3)
    pole(p3, LP, reach=0.3)
    pole(p3, RP, reach=0.3)
    for dy, acc in ((0.62, False), (0.0, True), (-0.62, False)):
        smallx(p3, (0, dy), accent=acc)
        fibre(p3, LP, (-0.13, dy))
        fibre(p3, RP, (0.13, dy))
    p3.caption = "metaphase"

    # 4 anaphase
    cell(p4)
    pole(p4, LP, reach=0.3)
    pole(p4, RP, reach=0.3)
    for dy, acc in ((0.62, False), (0.0, True), (-0.62, False)):
        smallrod(p4, (-0.58, dy), accent=acc)
        smallrod(p4, (0.58, dy), accent=acc)
        fibre(p4, LP, (-0.58, dy))
        fibre(p4, RP, (0.58, dy))
    p4.caption = "anaphase"

    # 5 telophase
    cell(p5)
    for cx, acc_dy in ((-0.82, 0.0), (0.82, 0.0)):
        p5.circle((cx, 0), 0.64, color=ENVELOPE, width=1.3, fill=tint(ENVELOPE, 0.9))
        for dy, acc in ((0.34, False), (0.0, True), (-0.34, False)):
            smallrod(p5, (cx, dy), accent=acc)
    p5.caption = "telophase"
