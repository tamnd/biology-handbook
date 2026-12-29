"""M2, Chapter 9, fig:m2-09-borrowed-carbon. Pyruvate, oxaloacetate and phosphoenolpyruvate as numbered carbons.

Carbon 1 is the acid end, carbon 2 has the oxygen, carbon 3 is the methyl carbon, which takes the borrowed carbon."""

from _m2_09 import BACK, HOT, MARK, carbon, enzyme, inch, lines, phosphate, tint
from _m2_map import coin
from bhb.figlib import LABEL, figure

PANELS = 4
X, Y, D = 0.22, 0.42, 0.23


def at(k):
    return (X + (k - 1) * D, Y)


def row(c, n, double=False):
    c.segment(at(1), at(2) if double else at(n), color="ink", width=1.1)
    if double:
        for s in (-0.024, 0.024):
            c.segment((at(2)[0], Y + s), (at(3)[0], Y + s), color="ink", width=1.1)
    for k in range(1, 4):
        carbon(c, at(k), k)


def loan(c, p):
    c.circle(p, 0.085, fill=tint(HOT, 0.45), color="ink", width=0.7, layer=MARK)


@figure("m2-09-borrowed-carbon", size=(5.29, 2.1), panels=PANELS, share=True, ratios=(1, 1, 1, 1),
        alt="Four panels. One: pyruvate as three numbered discs, and an enzyme that holds an orange disc. Two: the four"
            " discs in a row, oxaloacetate. Three: the orange disc leaves as carbon dioxide, and two dots stay at carbon"
            " 3. Four: a double bond between 2 and 3 and a phosphate on carbon 2.")
def draw(one, two, three, four):
    for c in (one, two, three, four):
        inch(c)
        for p in ((-0.03, 0.0), (1.17, 1.40)):
            c.circle(p, 0.001, color="white", width=0.1, layer=BACK)
    row(one, 3)
    enzyme(one, (0.88, 0.90), 0.56, 0.44)
    loan(one, (0.74, 0.90))
    coin(one, (0.34, 1.22), 3, r=0.085, word="right")
    one.path([(0.42, 1.13), (0.61, 0.99)], color="muted", width=0.9, arrow="->")
    lines(one, (at(2)[0], 0.12), "pyruvate", pos="center")

    row(two, 4)
    loan(two, at(4))
    lines(two, ((at(1)[0] + at(4)[0]) / 2, 0.12), "oxaloacetate", pos="center")

    row(three, 3)
    loan(three, (1.02, 0.95))
    three.path([(0.82, 0.62), (0.95, 0.84)], color="muted", width=0.9, arrow="->")
    three.label((1.02, 1.07), r"\mathrm{CO_{2}}", pos="above")
    for s in (-0.035, 0.035):
        three.circle((at(3)[0] + 0.135, Y + s), 0.019, fill="ink", color="ink", width=0.2, layer=LABEL)

    row(four, 3, double=True)
    x, _ = at(2)
    four.segment((x, Y), (x, Y + 0.24), color="ink", width=1.1)
    phosphate(four, (x, Y + 0.24))
    coin(four, (x, 1.22), 3, r=0.085, word="right", name="GTP")
    four.path([(x, 1.10), (x, Y + 0.36)], color="muted", width=0.9, arrow="->")
    lines(four, (0.565, 0.12), "phosphoenolpyruvate", pos="center")
    for c, word in ((one, "load"), (two, "join"), (three, "unload"), (four, "hand over")):
        c.caption = word
