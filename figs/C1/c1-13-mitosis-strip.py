"""C1, Chapter 13, fig:mitosis-strip. The five steps of mitosis in one round animal cell, matching the five steps of
mech:mitosis, so PANELS = 5. Three chromosomes, one in the rust-red accent to follow from a joined X in panel 1 to one
single rod at each pole in panel 4. A drawing of our own, schematic, not to scale."""

from _c1_kit import inches
from bhb.figlib import figure, tint

from bhb.figlib import tint
from _c1_13 import CHROMO, ENVELOPE, FOLLOW, fibre, nucleus, pair, pole, stage

CODE = "C1"

PANELS = 5

RC = 1.5          # the radius of the cell
LP, RP = (-1.3, 0), (1.3, 0)   # the two poles, left and right


def cell(c):
    c.circle((0, 0), RC, color="ink", width=1.3, fill=tint(CYTO, 0.85))


@figure("c1-13-mitosis-strip", size=(5.35, 3.45), alt="Five panels in two rows showing one round animal cell, with a key of the parts. Panel 1, prophase:"
            " short paired rods inside the nucleus, two star-shaped centrosomes outside it sending out fibres."
            " Panel 2, prometaphase: the nuclear membrane is gone, fibres reach in and touch the chromosomes."
            " Panel 3, metaphase: all chromosomes line up in a single row across the middle, fibres running to"
            " both ends. Panel 4, anaphase: each chromosome has split, and the halves move toward the two ends."
            " Panel 5, telophase: two groups of chromosomes at the two ends, each wrapped in a new membrane. Each"
            " panel is numbered to match the steps.")
def mitosis_strip(c):
    inches(c, 5.35, 3.45)
    cells = (("pro", "prophase"), ("prometa", "prometaphase"), ("meta", "metaphase"), ("ana", "anaphase"), ("telo", "telophase"))
    for k, (name, words) in enumerate(cells):
        x, y = 0.86 + 1.75 * (k % 3), (2.6, 0.9)[k // 3]
        stage(c, (x, y), 0.7, name)
        c.text((x - 0.78, y + 0.55), str(k + 1), pos="center", color="accent")
        c.text((x, y - 0.83), words, pos="center")
    x = 3.68
    pair(c, (x, 1.42), 0.26, 0, FOLLOW, 0.05, open=0.03)
    c.text((x + 0.17, 1.42), "chromosome to follow", pos="right", gap=0)
    pair(c, (x, 1.08), 0.26, 0, CHROMO, 0.05, open=0.03)
    c.text((x + 0.17, 1.08), "other chromosomes", pos="right", gap=0)
    pole(c, (x, 0.75), reach=0.12, r=0.035)
    c.text((x + 0.17, 0.75), "centrosome", pos="right", gap=0)
    fibre(c, (x - 0.12, 0.44), (x + 0.12, 0.44), width=1.0)
    c.text((x + 0.17, 0.44), "fibre", pos="right", gap=0)
    c.segment((x - 0.12, 0.15), (x + 0.12, 0.15), color=ENVELOPE, width=1.6)
    c.text((x + 0.17, 0.15), "nuclear membrane", pos="right", gap=0)
