"""M2, Chapter 2, fig:m2-02-summary. The chapter in three pictures."""

from _m2_02 import coin, inch, molecule, phosphate, push, say, w
from bhb.figlib import figure

PANELS = 3
W, H = w(0.97), 2.25
PW, PH = 1.70, 1.75


@figure("m2-02-summary", size=(W, H), aspect="equal", panels=PANELS, cols=3,
        alt="Three panels. Products: two steps, ATP and water on the upper one, ADP and phosphate on the lower one, with an arrow down. Distance: a line that falls to the "
            "right, with a mark for rest at the top, one for the standard mixture and one for the cell far below. Handover: a coin with three dots gives a disc marked P "
            "to a round molecule, and the coin has two dots.")
def summary(a, b, d):
    for c, words in ((a, "lower products"), (b, "distance pays"), (d, "a phosphate is handed over")):
        c.view(0, PW, 0, PH)
        inch(c)
        c.caption = words
    a.path([(0.06, 1.32), (0.96, 1.32)], color="ink", width=2.0)
    a.path([(0.74, 0.42), (1.64, 0.42)], color="ink", width=2.0)
    a.label((0.51, 1.36), r"\mathrm{ATP} + \mathrm{H_{2}O}", pos="above", gap=0)
    a.label((1.19, 0.38), r"\mathrm{ADP} + \mathrm{P_{i}}", pos="below", gap=0)
    a.arrow((0.85, 1.29), (0.85, 0.45), color="accent", width=2.0)

    p, q = (0.20, 1.52), (1.55, 0.18)
    b.path([p, q], color="accent", width=2.0)
    for t, words, side in ((0.0, "rest", 1), (0.47, "standard", 1), (0.86, "cell", -1)):
        x, y = p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])
        b.circle((x, y), 0.055, fill="ink", color="white", width=0.9)
        say(b, x + side * 0.11, y + side * 0.06, words, pos="right" if side > 0 else "left", gap=0)

    molecule(d, (1.30, 1.30), 0.20)
    coin(d, (0.32, 1.30), n=3, r=0.15, word=None)
    push(d, (0.50, 1.40), (1.06, 1.38), bend=0.10)
    d.arrow((0.85, 1.02), (0.85, 0.74), color="ink", width=1.2)
    coin(d, (0.32, 0.42), n=2, r=0.15, word=None)
    molecule(d, (1.30, 0.42), 0.20)
    phosphate(d, (1.03, 0.42), r=0.095)
