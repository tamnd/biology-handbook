"""G2, Chapter 10, fig:g2-10-lac-switch (section 3), with mech:g2-10-lac-switch. The lac operon without glucose, in four steps."""

from _g2_10 import REP, dna, dot, gene, inch, polymerase, reading, repressor, say, wave
from bhb.figlib import figure, tint

PANELS = 4
W, H = 5.29, 3.3
GEN = tint("wall", 0.72)
NAMES = ["no lactose", "the inducer lifts it", "the genes are read", "the lactose is gone"]


@figure("g2-10-lac-switch", size=(W, H), panels=PANELS, cols=2, share=False,
        alt="Four panels, each with a line of DNA with promoter, operator O and the genes Z, Y and A. Panel a: a repressor sits on O, and a dashed arrow stands at the start. "
            "Panel b: small dots, the inducer, fill the repressor, which has left the DNA. Panel c: a plum polymerase reads along the genes, with a wavy message behind it. "
            "Panel d: the repressor sits on O again, and short bits of message lie around.")
def lac_switch(*panels):
    for k, c in enumerate(panels):
        inch(c, 2.56, 1.24)
        y = 0.36
        dna(c, 0.14, 2.42, y)
        gene(c, 0.24, 0.58, y, "P", italic=False)
        gene(c, 0.66, 0.96, y, "O", fill=tint("series2", 0.72), color=REP)
        for a, b, word in ((1.08, 1.60, "Z"), (1.66, 1.98, "Y"), (2.04, 2.30, "A")):
            gene(c, a, b, y, word, fill=GEN)
        reading(c, 0.62, 2.34, y - 0.27, on=k == 2)
        if k in (0, 3):
            repressor(c, 0.81, y + 0.12, 1.25)
        if k == 1:
            repressor(c, 0.98, y + 0.26, 1.2, turn=16, full=True)
            for p in ((1.42, 1.04), (1.66, 0.78), (1.86, 1.08), (2.10, 0.86), (0.30, 1.02)):
                dot(c, *p)
        if k == 2:
            polymerase(c, 1.62, y + 0.02, 1.15)
            wave(c, [(1.52, 0.66), (1.30, 0.84), (0.98, 0.94), (0.60, 0.90)], waves=7)
            c.text((0.54, 0.90), "5'", pos="left", gap=0)
            repressor(c, 2.24, 0.72, 1.0, turn=-14, full=True)
        if k == 3:
            for p in ([(1.20, 0.86), (1.42, 0.94)], [(1.62, 0.74), (1.80, 0.70)], [(1.90, 1.00), (2.16, 0.94)]):
                wave(c, p, waves=2)
        c.caption = NAMES[k]
