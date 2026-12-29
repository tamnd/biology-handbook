"""M2, Chapter 7, fig:m2-07-summary. The chain, the protons and the count on one page."""

from _m2_07 import CYTC, I, II, III, IV, RED, SYN, bend, card, coin, diamond, inch, lines, membrane, protein, quinone, square
from bhb.figlib import figure

S = 0.041


@figure(
    "m2-07-summary",
    size=(5.28, 2.9),
    alt=(
        "Above, the membrane with complexes I, II, III and IV, ubiquinone, cytochrome c and ATP synthase. A blue arrow goes down at"
        " complexes I, III and IV, and one comes up at ATP synthase beside a coin of ATP. Oxygen becomes water at complex IV. Below,"
        " four boxes: NADH, 10 protons out; FADH2, 6 out; one ATP, 4 back; one glucose, 30 to 32 ATP."
    ))
def draw(c):
    inch(c)
    membrane(c, [(0.0, 0), (1.5, 0), (3.5, 0), (5.16, 0)], S)
    x1, x2, x3, x4, xs = 0.56, 1.42, 2.08, 2.92, 4.12
    for code, x in ((I, x1), (II, x2), (III, x3), (IV, x4), (SYN, xs)):
        protein(c, code, (x, 0), S)
    protein(c, CYTC, (2.52, -0.22), S)
    quinone(c, (1.13, 0.02), S)
    quinone(c, (1.64, 0.02), S)
    square(c, (0.04, 0.87), r=0.065, word="above")
    bend(c, (0.10, 0.81), (0.17, 0.60), up=0.03, color=RED, width=1.2)
    for x in (x1 + 0.15, x3 + 0.16, x4 + 0.12):
        c.arrow((x, 0.13), (x, -0.40), color="water", width=2.0, layer=6)
    c.arrow((xs - 0.07, -0.40), (xs - 0.07, 0.13), color="water", width=2.0, layer=6)
    c.label((2.74, 0.60), r"\mathrm{O_2}", pos="center")
    c.label((3.42, 0.60), r"\mathrm{H_2O}", pos="center")
    bend(c, (2.76, 0.50), (2.94, 0.12), up=0.05, width=1.2, layer=6)
    bend(c, (3.03, 0.12), (3.30, 0.50), up=0.05, width=1.2, layer=6)
    coin(c, (xs + 0.52, 0.78), r=0.10)
    y0, y1 = -1.28, -0.62
    ws = [("NADH", "10 out"), ("FADH", "6 out"), ("one ATP", "4 back"), ("one glucose", "30 to 32 ATP")]
    for k, (top, low) in enumerate(ws):
        x = 0.60 + 1.32 * k
        card(c, x - 0.60, y0, x + 0.60, y1)
        if k == 0:
            square(c, (x - 0.22, y1 - 0.18), r=0.06)
        elif k == 1:
            diamond(c, (x - 0.24, y1 - 0.18), r=0.08)
        else:
            c.text((x, y1 - 0.18), top)
        lines(c, (x, y0 + 0.18), low, color="water" if k < 3 else "ink")
