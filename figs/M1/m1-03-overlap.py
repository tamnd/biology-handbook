"""M1, Chapter 3, fig:m1-03-overlap. The pieces of the B chain that Sanger and Tuppy laid over each other."""

from _m1_03 import B_CHAIN, CODE, SHADE, chain, inch, say  # noqa: F401
from bhb.figlib import BACK, figure, tint

STEP = 0.176
ACID = [(1, 8, 0), (9, 14, 0), (16, 20, 0), (20, 23, 1), (27, 30, 0)]
ENZYMES = [(1, 11, 0, "pepsin"), (12, 16, 0, "pepsin"), (17, 24, 0, "pepsin"), (23, 29, 1, "trypsin")]


@figure(
    "m1-03-overlap",
    size=(5.29, 2.75),
    alt=(
        "Three rows. Top: the B chain of cattle insulin as 30 beads with the letters "
        "FVNQHLCGSHLVEALYLVCGERGFFYTPKA and numbers at 1, 10, 20 and 30. Second row: five bars from acid. They "
        "cover the residues 1 to 8, 9 to 14, 16 to 20, 20 to 23 and 27 to 30. Third row: four longer bars from "
        "enzymes. They cover 1 to 11, 12 to 16, 17 to 24 and 23 to 29. Each gap between the acid stretches is "
        "crossed by a bar of the third row."
    ))
def overlap(c):
    inch(c)

    def bar(a, b, y, fill, words=""):
        x0, x1 = (a - 1) * STEP - 0.075, (b - 1) * STEP + 0.075
        c.rounded_rect(x0, y - 0.09, x1, y + 0.09, 0.03, fill=fill, color="ink", width=0.8)
        if words:
            c.text(((x0 + x1) / 2, y), words)

    y = 2.1
    chain(c, 0, y, B_CHAIN, STEP, 0.083)
    for n in (1, 10, 20, 30):
        c.text(((n - 1) * STEP, y + 0.1), f"${n}$", pos="above", color="muted")
    # the edges where the acid left a gap
    for x in (8.5, 15, 20.5, 25):
        c.segment(((x - 1) * STEP, y - 0.14), ((x - 1) * STEP, 0.27), color="muted", width=0.7, dash="dashed", layer=BACK)
    say(c, -0.08, 1.77, "pieces from acid", pos="right", gap=0, halo=True)
    for a, b, low in ACID:
        bar(a, b, 1.52 - 0.23 * low, SHADE)
    say(c, -0.08, 0.93, "pieces from enzymes", pos="right", gap=0, halo=True)
    for a, b, low, name in ENZYMES:
        bar(a, b, 0.68 - 0.25 * low, tint("accent", 0.72), name)
