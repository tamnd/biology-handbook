"""G2, Chapter 10, fig:g2-10-lambda-switch (section 6), with mech:g2-10-lambda-switch. The right operator of lambda in three states."""

from _g2_10 import REP, cro, cut_repressor, dna, gene, inch, reading, repressor
from bhb.figlib import figure, tint

PANELS = 3
W, H = 5.29, 3.55
GEN = tint("wall", 0.72)
OPS = {"3": 2.10, "2": 2.52, "1": 2.94}
NAMES = ["peace", "damage", "outbreak"]


@figure("g2-10-lambda-switch", size=(W, H), panels=PANELS, cols=1, share=False,
        alt="Three panels, each with one line of DNA with gene cI at the left, three operators 3, 2, 1 in the middle and gene cro at the right. Panel a: orange repressor pairs on 2 "
            "and 1, a full arrow to the left into cI, a dashed arrow to the right. Panel b: cut repressors float above empty operators. Panel c: a small green Cro sits on 3, a "
            "dashed arrow to the left, a full arrow to the right into cro.")
def lambda_switch(*panels):
    for k, c in enumerate(panels):
        inch(c, 5.04, 0.94)
        y = 0.34
        dna(c, 0.16, 4.88, y)
        gene(c, 0.40, 1.66, y, "cI", fill=GEN)
        gene(c, 3.40, 4.64, y, "cro", fill=GEN)
        for word, x in OPS.items():
            gene(c, x - 0.18, x + 0.18, y, word, fill=tint("series2", 0.72), color=REP, italic=False)
        reading(c, 1.84, 0.44, y - 0.25, on=k == 0)
        reading(c, 3.18, 4.60, y - 0.25, on=k == 2)
        if k == 0:
            for word in "21":
                repressor(c, OPS[word], y + 0.12, 1.08)
        elif k == 1:
            for x, h, turn in ((1.96, 0.545, 14), (2.60, 0.53, -8), (3.22, 0.555, 16)):
                cut_repressor(c, x, h, 0.80, turn)
        else:
            cro(c, OPS["3"], y + 0.11, 1.35)
        c.caption = NAMES[k]
