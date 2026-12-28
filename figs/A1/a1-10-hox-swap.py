"""A1, Chapter 10, fig:a1-10-hox-swap (section 4). The limbs of the eight thorax rings of Parhyale with and without the normal amount of the protein Ubx, after
the text and the pictures of Liubicich and others 2009. The height of a bar gives more or less protein, not a measured amount."""

from _a1_10 import GREY, limb, say, w
from bhb.figlib import figure

PANELS = 2
W = w(1)
X0, STEP = 1.55, 0.48


def row(c, kinds, bars, new):
    c.view(0, W, 0, 1.64)
    y = 0.96
    for k, ((kind, s), h) in enumerate(zip(kinds, bars, strict=True)):
        x = X0 + STEP * k
        c.polygon([(x - STEP / 2, y), (x + STEP / 2, y), (x + STEP / 2, y + 0.16), (x - STEP / 2, y + 0.16)], fill="white", color="ink", width=0.7)
        if h:
            c.polygon([(x - 0.13, y + 0.24), (x + 0.13, y + 0.24), (x + 0.13, y + 0.24 + h), (x - 0.13, y + 0.24 + h)], fill=GREY, color=None)
        c.segment((x - 0.17, y + 0.24), (x + 0.17, y + 0.24), color="ink", width=0.8)
        limb(c, x, y, s, kind, fill="accent" if k in new else GREY)
        say(c, x, 0.12, f"T{k + 1}")
    say(c, 1.20, y + 0.38, "protein", pos="left")
    say(c, 1.20, y - 0.30, "limb", pos="left")


@figure("a1-10-hox-swap", size=(W, 3.55), aspect="equal", panels=PANELS, cols=1,
        alt="Two rows of eight limbs, T1 to T8, with a bar above each for the amount of a protein. Panel a, normal: T1 is a short jaw leg with no protein, T2 and T3 end in claws with little protein, and T4 to T8 are "
            "long walking legs with much protein. Panel b, less protein: all bars are lower. T2 is now a short jaw leg and T3 is between a claw and a jaw leg, both in colour. T4 to T8 are still walking legs.")
def swap(a, b):
    jaw, claw, leg = ("jaw leg", 0.95), ("claw", 0.60), ("leg", 0.66)
    row(a, [jaw, claw, claw, *[leg] * 5], [0, 0.14, 0.14, 0.36, 0.40, 0.40, 0.40, 0.40], ())
    a.caption = "normal"
    row(b, [jaw, ("jaw leg", 0.95), ("claw", 0.44), *[leg] * 5], [0, 0.03, 0.03, 0.15, 0.17, 0.17, 0.17, 0.17], (1, 2))
    b.caption = "less protein"
