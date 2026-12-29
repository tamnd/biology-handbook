"""G2, Chapter 10, fig:g2-10-partial-diploid (section 3). Lines 5 and 6 of the logic table, both without an inducer."""

from _g2_10 import CELL, REP, dna, gene, head, inch, reading, repressor, say
from bhb.figlib import BACK, figure, tint

W, H = 5.29, 3.0
OP = tint("series2", 0.72)
GEN = tint("wall", 0.72)


@figure("g2-10-partial-diploid", size=(W, H),
        alt="Two cells, each with two lines of DNA. Left cell: the upper DNA has a crossed-out gene I, the lower a healthy one. Repressors from the lower DNA sit on the operators "
            "of both, and both arrows are dashed. Right cell: the operator of the upper DNA is changed and empty although repressors are there, and a full arrow leads into its "
            "gene Z. The lower DNA is held shut.")
def partial_diploid(c):
    inch(c, W, H)
    for k, x in enumerate((0.02, 2.70)):
        head(c, x + 1.285, H - 0.12, ("Line 5", "Line 6")[k])
        c.rounded_rect(x, 0.04, x + 2.57, H - 0.30, 0.34, fill=CELL, color="ink", width=1.2, layer=BACK)
        for row, y in enumerate((1.72, 0.54)):
            dna(c, x + 0.24, x + 2.33, y)
            bad_i = k == 0 and row == 0
            bad_o = k == 1 and row == 0
            gene(c, x + 0.36, x + 0.78, y, "I", fill=GEN, broken=bad_i)
            gene(c, x + 1.08, x + 1.36, y, r"O\textsuperscript{\,c}" if bad_o else "O", fill="white" if bad_o else OP, color=REP)
            z = row == 1
            gene(c, x + 1.50, x + 2.20, y, "Z", fill=GEN, broken=z)
            reading(c, x + 1.42, x + 2.24, y - 0.26, on=bad_o)
            if not bad_o:
                repressor(c, x + 1.22, y + 0.12, 1.1)
        if k == 0:
            c.arrow((x + 0.57, 0.67), (x + 0.57, 0.96), color="muted", width=0.9)
            repressor(c, x + 0.57, 1.00, 0.95)
        else:
            repressor(c, x + 0.62, 1.96, 0.95, turn=14)
            repressor(c, x + 1.86, 0.98, 0.95, turn=-12)
