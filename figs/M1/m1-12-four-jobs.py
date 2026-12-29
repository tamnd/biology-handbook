"""M1, Chapter 12, fig:m1-12-four-jobs. Four things that a group of an enzyme can do for a reaction: hold, move a
proton, bring an electron pair, steady a charge."""

from _m1_12 import ENZ, OILY, PLUS, POLAR, SUB, Mol, dots, his, inch, push, wall
from bhb.figlib import BACK, figure

FLOOR = [(0.05, 0.02), (0.08, 0.20), (0.70, 0.22), (1.30, 0.20), (2.30, 0.22), (2.36, 0.02), (1.2, -0.04)]


@figure("m1-12-four-jobs", size=(5.17, 3.1), panels=4, cols=2, share=True,
        alt="Four panels, each with a side chain at the plum edge of an enzyme and a piece of substrate in blue."
            " Panel a, hold: the ring of phenylalanine lies between oily side chains. Panel b, move a proton: a"
            " histidine ring takes a proton from an O-H, with a curved arrow from the lone pair of its nitrogen."
            " Panel c, bring a pair: the oxygen of a serine points with a curved arrow at a carbonyl carbon. Panel d,"
            " steady a charge: two N-H groups point at an oxygen with a minus sign.")
def draw(hold, proton, pair, charge):
    inch(hold, 0.965)
    wall(hold, [(0.05, 0.02), (0.08, 0.80), (0.62, 0.86), (0.76, 0.62), (0.80, 0.30), (1.20, 0.18), (1.60, 0.30),
                (1.64, 0.62), (1.78, 0.86), (2.32, 0.80), (2.36, 0.02), (1.2, -0.04)])
    for x, y in ((0.74, 0.52), (0.92, 0.24), (1.48, 0.24), (1.66, 0.52)):
        hold.circle((x, y), 0.095, fill=OILY, color=ENZ, width=0.7)
    x, y, r = 1.20, 0.62, 0.17
    six = [(x, y + r), (x + 0.87 * r, y + r / 2), (x + 0.87 * r, y - r / 2), (x, y - r), (x - 0.87 * r, y - r / 2),
           (x - 0.87 * r, y + r / 2)]
    spec = "; ".join(f"C{i + 1} {a:.3f},{b:.3f}" for i, (a, b) in enumerate(six))
    Mol(hold, (0, 0), spec + "; C7 1.20,0.96; C8 1.20,1.14; C9 1.02,1.22; C10 1.38,1.22",
        rings="C1=C2 C2-C3 C3=C4 C4-C5 C5=C6 C6-C1 C1-C7 C7-C8 C8-C9 C8-C10", b=1.0, base=SUB)
    hold.caption = "hold"

    inch(proton, 0.965)
    wall(proton, [(0.05, 0.02), (0.08, 0.98), (0.24, 1.14), (0.42, 0.96), (0.46, 0.40), (0.70, 0.24), (1.30, 0.20),
                  (2.30, 0.22), (2.36, 0.02), (1.2, -0.04)])
    proton.circle((0.80, 0.68), 0.26, fill=PLUS, color=None, layer=BACK, opacity=0.6)
    his(proton, (0.80, 0.68), stem=(0.36, 0.86))
    dots(proton, (1.08, 0.68), 0, color=ENZ)
    Mol(proton, (0, 0), "H1 1.42,0.68; O1 1.72,0.68; R1 1.94,0.84", rings="H1-O1 O1-R1", b=1.0, base=SUB)
    push(proton, (1.11, 0.73), (1.37, 0.745), 0.07)
    push(proton, (1.56, 0.65), (1.70, 0.60), -0.06)
    proton.caption = "move a proton"

    inch(pair, 0.965)
    wall(pair, FLOOR)
    pair.circle((0.86, 0.48), 0.17, fill=POLAR, color=None, layer=BACK, opacity=0.6)
    o = Mol(pair, (0, 0), "O1 0.86,0.48; C1 0.86,0.14; H1 0.66,0.62", rings="O1-C1 O1-H1", b=1.0, base=ENZ)
    Mol(pair, (0, 0), "C1 1.50,0.76; O2 1.50,1.04; R1 1.78,0.64; X1:R' 1.24,0.88", rings="C1=O2 C1-R1 C1-X1", b=1.0,
        base=SUB)
    dots(pair, o["O1"] + (0.10, 0.03), 15, color=ENZ)
    push(pair, o["O1"] + (0.13, 0.05), (1.47, 0.73), 0.08)
    push(pair, (1.55, 0.91), (1.59, 1.06), -0.07)
    pair.caption = "bring a pair"

    inch(charge, 0.965)
    wall(charge, FLOOR)
    Mol(charge, (0, 0), "N1 0.92,0.40; H1 1.05,0.60; C1 0.86,0.14", rings="N1-H1 N1-C1", b=1.0, base=ENZ)
    Mol(charge, (0, 0), "N1 1.48,0.40; H1 1.35,0.60; C1 1.54,0.14", rings="N1-H1 N1-C1", b=1.0, base=ENZ)
    Mol(charge, (0, 0), "O1:O- 1.20,0.86; C1 1.20,1.14; R1 1.46,1.24; X1:R' 0.94,1.24", rings="O1-C1 C1-R1 C1-X1", b=1.0,
        base=SUB)
    for x in (1.09, 1.31):
        charge.path([(x, 0.67), (1.20 + (x - 1.20) * 0.45, 0.79)], color="muted", width=1.1, dash="dotted")
    charge.caption = "steady a charge"
