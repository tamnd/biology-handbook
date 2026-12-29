"""M2, Chapter 7, fig:m2-07-three-stills. No oxygen, a blocked complex IV, an uncoupler: the same chain three times."""

from _m2_07 import SYN, I, III, IV, bend, carrier, coin, cross, inch, membrane, protein, proton, square
from bhb.figlib import figure

S, ROW = 0.0265, 1.16
X = {I: 0.46, III: 1.24, IV: 1.86, SYN: 2.66}
ROWS = [("no oxygen", True, "gone"), ("complex IV blocked", True, "blocked"), ("an uncoupler", False, "leak")]


@figure(
    "m2-07-three-stills",
    size=(5.35, 3.6),
    alt=(
        "The same piece of membrane three times, with complexes I, III and IV and ATP synthase. First row, no oxygen: the square NADH,"
        " ubiquinone and cytochrome c are full, a dashed empty ring where oxygen would be, no arrow of protons, no ATP. Second row, complex IV blocked: a cross on"
        " complex IV, the carriers are full in the same way, oxygen is there and not used. Third row, an uncoupler: the carriers are"
        " partly empty, protons go out and come back through the bare membrane, oxygen is used fast, no ATP."
    ))
def draw(c):
    inch(c)
    heads = [(3.80, r"\(\mathrm{O_2}\) used"), (4.72, "ATP made")]
    for x, words in heads:
        c.text((x, 0.62), words)
    for k, (name, full, kind) in enumerate(ROWS):
        y = -ROW * k
        membrane(c, [(0.0, y), (1.0, y), (2.0, y), (3.12, y)], S)
        for code, x in X.items():
            protein(c, code, (x, y), S, dots=False)
        c.text((0.86, y + 0.47), r"\textbf{" + name + "}", pos="right", gap=0)
        square(c, (0.10, y + 0.50), full=True, r=0.06, word=None)
        carrier(c, (0.93, y), full, 0.05)
        carrier(c, (1.57, y - 0.15), full, 0.05)
        if kind == "gone":
            c.circle((2.05, y + 0.30), 0.085, n=24, fill="none", color="muted", width=1.0, dash="dashed")
        elif kind == "blocked":
            c.label((2.05, y + 0.30), r"\mathrm{O_2}", pos="center")
            cross(c, (1.86, y), 0.10)
        else:
            c.label((2.05, y + 0.30), r"\mathrm{O_2}", pos="center")
            c.arrow((2.03, y + 0.19), (1.93, y + 0.05), width=1.6, layer=6)
            for x in (0.60, 1.24, 1.86):
                c.arrow((x, y + 0.02), (x, y - 0.30), color="water", width=1.7, layer=6)
            bend(c, (2.22, y - 0.33), (2.30, y + 0.22), up=0.03, color="water", width=2.2, layer=6)
            proton(c, (2.13, y - 0.31), 0.05)
            c.circle((2.24, y), 0.055, n=24, fill="white", color="ink", width=1.1, layer=5)
        for x, yes in ((3.80, kind == "leak"), (4.72, False)):
            if yes:
                c.text((x, y), "yes, fast")
            else:
                c.text((x, y), "none")
        coin(c, (2.98, y + 0.40), r=0.075, word=None)
        cross(c, (2.98, y + 0.40), 0.085, width=1.4)
        if k:
            c.segment((0.0, y + 0.66), (5.12, y + 0.66), color="light", width=0.6)
