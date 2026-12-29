"""M1, Chapter 2, fig:m1-02-oil-scale. The side chains between water and octanol (Fauchere and Pliska 1983, from AAindex)."""

from _m1_02 import CODE, KIND, card, hatch, inch, kind, lines, say, sign  # noqa: F401
from bhb.figlib import figure

PI = {
    "W": 2.25, "I": 1.80, "F": 1.79, "L": 1.70, "C": 1.54, "M": 1.23, "V": 1.22, "Y": 0.96, "P": 0.72, "A": 0.31,
    "T": 0.26, "H": 0.13, "G": 0.0, "S": -0.04, "Q": -0.22, "N": -0.60, "E": -0.64, "D": -0.77, "K": -0.99, "R": -1.01,
}  # fmt: skip


@figure("m1-02-oil-scale",
    size=(5.3, 2.95),
    alt="A bar chart with twenty bars, in order from the most oily to the least. The axis runs from minus 1.5 to 2.5."
    " Tryptophan 2.25, isoleucine 1.80, phenylalanine 1.79, leucine 1.70, cysteine 1.54, methionine 1.23, valine 1.22,"
    " tyrosine 0.96, proline 0.72, alanine 0.31, threonine 0.26, histidine 0.13, glycine 0, serine minus 0.04,"
    " glutamine minus 0.22, asparagine minus 0.60, glutamate minus 0.64, aspartate minus 0.77, lysine minus 0.99,"
    " arginine minus 1.01. Hatching and signs mark the kind.")
def draw_oil_scale(c):
    inch(c)
    u, x0, pitch = 0.68, 0.42, 0.24
    c.arrow((x0, -1.5 * u), (x0, 2.6 * u), width=0.9)
    for v in (-1, 0, 1, 2):
        c.segment((x0 - 0.04, v * u), (x0, v * u), width=0.8)
        c.label((x0 - 0.04, v * u), str(v), pos="left")
        if v:
            end = 12.6 if v == 1 else 20.2
            c.segment((x0, v * u), (x0 + end * pitch, v * u), color="light", width=0.5, layer=-1)
    c.segment((x0, 0), (x0 + 20 * pitch + 0.05, 0), width=0.9)
    for i, (a, v) in enumerate(PI.items()):
        x, k = x0 + 0.16 + pitch * i, kind(a)
        r = 0.075
        if v:
            c.polygon([(x - r, 0), (x + r, 0), (x + r, v * u), (x - r, v * u)], fill=KIND[k], color="ink", width=0.7)
            if k == "polar" and abs(v) > 0.1:
                hatch(c, x - r, 0, x + r, v * u)
        if k in ("plus", "minus"):
            sign(c, (x, v * u + (0.1 if v > 0 else -0.1)), "+" if k == "plus" else "-", 0.065)
        say(c, (x, -0.03 if v >= 0 else 0.0 if a == "Q" else 0.03), a, pos="below" if v >= 0 else "above", gap=1)
    # words on the sides
    c.arrow((x0 + 2.1, 2.08 * u), (x0 + 2.1, 2.5 * u), width=1.0, color="muted")
    say(c, (x0 + 2.2, 2.3 * u), "more in octanol", pos="right", gap=0)
    c.arrow((x0 + 0.35, -0.4 * u), (x0 + 0.35, -0.82 * u), width=1.0, color="muted")
    say(c, (x0 + 0.45, -0.6 * u), "more in water", pos="right", gap=0)
    # the key
    x, y = x0 + 3.25, 1.62 * u
    for j, (k, words) in enumerate((("oily", "oily"), ("polar", "polar"), ("plus", "can be positive"), ("minus", "can be negative"))):
        yy = y - 0.19 * j
        c.polygon([(x, yy - 0.055), (x + 0.16, yy - 0.055), (x + 0.16, yy + 0.055), (x, yy + 0.055)], fill=KIND[k],
                  color="ink", width=0.7)
        if k == "polar":
            hatch(c, x, yy - 0.055, x + 0.16, yy + 0.055)
        if k in ("plus", "minus"):
            sign(c, (x + 0.08, yy), "+" if k == "plus" else "-", 0.05)
        say(c, (x + 0.24, yy), words, pos="right", gap=0)
