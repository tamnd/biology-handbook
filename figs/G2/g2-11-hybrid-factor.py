"""G2, Chapter 11, fig:g2-11-hybrid-factor (section 3), with ev:g2-11-lexa-gal4. The logic of the test of Brent and Ptashne (1985)."""

from _g2_11 import GEN, REP, dna, gene, inch, lump, polymerase, reading, repressor, wave
from bhb.figlib import figure, tint

PANELS = 4
W, H = 5.29, 3.1
NAMES = ["operator, LexA only", "operator, LexA with GAL4", "no operator, LexA only", "no operator, LexA with GAL4"]


@figure("g2-11-hybrid-factor", size=(W, H), panels=PANELS, cols=2, share=False,
        alt="Four panels in two rows and two columns, each with a line of DNA and a gene. Rows: with the operator and without it. Columns: LexA only, and LexA joined to GAL4. Only the panel with the operator "
            "and the joined protein has a full arrow into the gene. The other three have dashed arrows.")
def hybrid(*panels):
    for k, c in enumerate(panels):
        inch(c, 2.56, 1.16)
        y, box, arm = 0.34, k < 2, k % 2 == 1
        on = box and arm
        dna(c, 0.14, 2.42, y)
        if box:
            gene(c, 0.38, 0.78, y, "", fill=tint("series2", 0.72), color=REP)
        gene(c, 1.40, 2.24, y, "gene", fill=GEN, italic=False)
        px, py = (0.58, y + 0.12) if box else (0.58, y + 0.26)
        repressor(c, px, py, 1.05, turn=0 if box else 12)
        if arm:
            lump(c, px + (0.22 if box else 0.16), py + 0.42, 0.13, "series1", key=3, a=1.35)
        reading(c, 1.40, 2.26, y - 0.24, on=on)
        if on:
            polymerase(c, 1.24, y + 0.02, 0.95)
            wave(c, [(1.42, 0.62), (1.66, 0.76), (1.94, 0.84), (2.28, 0.84)], waves=6)
        c.caption = NAMES[k]
