"""M2, Chapter 13, fig:m2-13-meeting-point. Many amino acids hand their amino group to one molecule."""

from _m2_13 import bar, bend, both, inch, lines, nitro
from _m2_map import square
from bhb.figlib import figure

ROWS = (("alanine", 3), ("aspartate", 4), ("leucine", 6), ("tyrosine", 9))


@figure(
    "m2-13-meeting-point",
    size=(5.3, 3.1),
    alt=(
        "On the left four bars of different lengths, alanine, aspartate, leucine and tyrosine, each with a full disc"
        " marked N. Double arrows lead to glutamate in the middle, a bar of five carbon atoms with a full disc. To the"
        " right a double arrow leads to ammonium, a single full disc, with NAD to NADH. An arrow leads back to"
        " 2-oxoglutarate, a bar without a disc."
    ))
def meeting(c):
    inch(c)
    gx, gy = 2.62, 1.3
    c.circle((gx + 0.27, gy + 0.02), 0.62, n=60, fill="#F4F5F7", color="muted", width=0.8, layer=0)
    bar(c, gx, gy, 5, 1, nr=0.095, letter=True)
    c.text((gx + 0.27, gy + 0.24), "glutamate")
    c.text((gx + 0.27, gy - 0.24), "5 carbons")
    ends = ((2.32, 1.68), (2.2, 1.42), (2.2, 1.18), (2.32, 0.92))
    for k, (name, n) in enumerate(ROWS):
        y = 2.5 - 0.8 * k
        _, right, _ = bar(c, 0.0, y, n, 1, nr=0.095, letter=True)
        c.text((-0.06, y + 0.2), name, pos="right", gap=0)
        both(c, (right[0] + 0.1, y), ends[k])
    # the way out
    both(c, (3.6, gy + 0.02), (4.35, gy + 0.02))
    nitro(c, (4.55, gy + 0.02), r=0.105, letter=True)
    c.text((4.55, gy - 0.22), "ammonium")
    bend(c, (3.66, gy + 0.54), (4.32, gy + 0.54), -0.2, width=1.0)
    square(c, (3.58, gy + 0.62), full=False, word="above")
    square(c, (4.4, gy + 0.62), full=True, word="above")
    # the bar goes back
    bar(c, 2.68, 0.0, 5)
    c.text((2.9, -0.22), "2-oxoglutarate")
    bend(c, (3.22, 0.72), (3.32, 0.06), 0.12, width=1.0)
    bend(c, (2.55, 0.06), (2.62, 0.72), 0.12, width=1.0)
    lines(c, (3.52, 0.38), "the bar goes back|for the next one", pos="right", align="left")
