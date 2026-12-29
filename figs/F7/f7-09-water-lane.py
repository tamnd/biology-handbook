"""F7, Chapter 9, fig:f7-09-water-lane. The same three samples on two days, with a clean lane of water and a dirty one."""

from _f7_09 import CODE, gel, inch, say  # noqa: F401
from bhb.figlib import figure

W, H = 2.36, 1.7
NAMES = ("ladder", "water", "yeast", "1", "2", "3")


@figure(
    "f7-09-water-lane",
    size=(5.3, 2.35),
    alt=(
        "Two drawn gels, a and b, each with six lanes: a ladder of known lengths, water, known yeast, and the samples 1, 2 "
        "and 3. The wells are at the top. In gel a the water lane is empty, the known yeast has a strong band at 200 base "
        "pairs, sample 1 and 3 have a band there and sample 2 has none. In gel b all lanes have a band at 200 base pairs, "
        "and the lane of water has one too, weaker than the others."
    ))
def water_lane(c):
    inch(c)
    for x, name, strength in ((0, "(a)", (0, 1.0, 0.85, 0, 0.75)), (2.56, "(b)", (0.45, 1.0, 0.95, 0.7, 0.9))):
        xs = gel(c, x, 0, W, H, strength)
        for u, w in zip(xs, NAMES, strict=True):
            say(c, u, H + 0.13, w)
        say(c, x, H + 0.38, name, pos="right", gap=0)
    say(c, -0.04, 0.38 * H, "$200$", pos="left", gap=0)
