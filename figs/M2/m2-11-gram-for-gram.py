"""M2, Chapter 11, fig:m2-11-gram-for-gram. ATP from one gram of three fuels, calculated in the text.

106 / 256.42 and 32 / 162.14 mol for each gram; with three parts of water a gram of the stored glycogen holds 0.25 g."""

from _m2_11 import inch, lines
from bhb.figlib import figure, tint

ROWS = [("palmitic acid", 413, 0), ("dry glycogen", 197, 0), ("glycogen with|3 parts of water", 49, 3), ("glycogen with|4 parts of water", 39, 4)]


@figure(
    "m2-11-gram-for-gram",
    size=(5.35, 2.35),
    alt=(
        "Four bars with the ATP from one gram, in thousandths of a mole: palmitic acid 413, dry glycogen 197, glycogen with three parts of water"
        " 49, glycogen with four parts of water 39. Beside each bar stands one gram as a square: full for the first two, and one quarter"
        " or one fifth full for the glycogen with its water."
    ))
def bars(c):
    inch(c)
    k = 2.75 / 413
    for i, (say, v, water) in enumerate(ROWS):
        y = -0.5 * i
        lines(c, (-0.36, y), say, pos="left", align="right")
        a = 0.15
        c.polygon([(-0.17 - a, y - a), (-0.17 + a, y - a), (-0.17 + a, y + a), (-0.17 - a, y + a)], fill="white" if not water else tint("water", 0.75), color="ink", width=0.8, layer=2)
        h = 2 * a / (1 + water)
        c.polygon([(-0.17 - a, y - a), (-0.17 + a, y - a), (-0.17 + a, y - a + h), (-0.17 - a, y - a + h)], fill="accent" if i == 0 else "muted", color="ink", width=0.8, layer=3)
        x0 = 0.12
        c.polygon([(x0, y - 0.13), (x0 + k * v, y - 0.13), (x0 + k * v, y + 0.13), (x0, y + 0.13)], fill="accent" if i == 0 else "muted", color=None, layer=2)
        c.text((x0 + k * v + 0.05, y), str(v), pos="right")
    c.segment((0.12, 0.22), (0.12, -1.72), width=1.0)
    c.text((1.5, -1.92), "ATP from one gram, in thousandths of a mole")
