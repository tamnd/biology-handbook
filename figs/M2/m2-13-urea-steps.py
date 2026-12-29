"""M2, Chapter 13, fig:m2-13-urea-steps. One round of the urea cycle in six panels."""

from _m2_13 import MATRIX, bar, bend, carbon, drop, inch, nitro, ornithine, phosphate
from _m2_map import coin
from bhb.figlib import BACK, figure

PANELS = 6
W, H = 1.66, 1.36


def room(c, n, shade):
    """The frame of a panel with its number; shade is the share of its width that lies in the matrix."""
    inch(c)
    c.scale_for = lambda width, height: (2.54 * 0.95, 2.54 * 0.95)
    if shade:
        c.path([(0, 0), (shade * W, 0), (shade * W, H), (0, H)], closed=True, fill=MATRIX, color=None, layer=BACK)
    c.path([(0, 0), (W, 0), (W, H), (0, H)], closed=True, color="muted", width=0.8, layer=BACK)
    c.text((0.11, H - 0.13), r"\textbf{" + str(n) + "}")


@figure(
    "m2-13-urea-steps",
    size=(5.32, 3.5),
    panels=PANELS,
    cols=3,
    share=True,
    alt=(
        "Six panels with one grey bar, ornithine. One and two, shaded: a carbon with a full disc is made with two ATP and"
        " sits on the bar. Three: aspartate brings a striped disc, one ATP becomes AMP. Four: fumarate leaves. Five: water"
        " comes in, and urea leaves with both discs. Six: the bare bar goes back into the shaded room."
    ))
def steps(one, two, three, four, five, six):
    # 1: ammonium and bicarbonate
    c = one
    room(c, 1, 1)
    nitro(c, (0.36, 1.12))
    c.text((0.5, 1.12), "ammonium", pos="right", gap=0)
    carbon(c, (0.36, 0.86))
    c.text((0.5, 0.86), "bicarbonate", pos="right", gap=0)
    c.arrow((0.36, 0.7), (0.36, 0.34), width=1.1)
    for x in (0.62, 0.80):
        coin(c, (x, 0.60), word="right" if x > 0.7 else None)
        coin(c, (x, 0.34), n=2, word="right" if x > 0.7 else None)
    bend(c, (0.52, 0.60), (0.52, 0.34), -0.07, width=0.9)
    nitro(c, (0.2, 0.16))
    carbon(c, (0.37, 0.16))
    phosphate(c, (0.525, 0.16))
    c.caption = "carbamoyl phosphate"

    # 2: citrulline
    c = two
    room(c, 2, 1)
    ornithine(c, 0.2, 0.86)
    c.text((0.44, 1.05), "ornithine")
    nitro(c, (1.02, 1.03))
    carbon(c, (1.02, 0.86))
    phosphate(c, (1.175, 0.86))
    c.arrow((0.72, 0.7), (0.72, 0.46), width=1.1)
    bend(c, (0.76, 0.66), (1.12, 0.52), -0.06, width=0.9)
    phosphate(c, (1.24, 0.5))
    ornithine(c, 0.3, 0.22, 1)
    c.caption = "citrulline"

    # 3: aspartate comes, one ATP becomes AMP
    c = three
    room(c, 3, 0)
    nitro(c, (0.72, 0.98), True)
    bar(c, 0.87, 0.98, 4)
    c.text((1.0, 1.17), "aspartate")
    c.arrow((0.74, 0.82), (0.74, 0.46), width=1.1)
    coin(c, (1.02, 0.74), word="right")
    coin(c, (1.02, 0.48), n=1, word="right")
    bend(c, (0.92, 0.74), (0.92, 0.48), -0.07, width=0.9)
    p, _, s = ornithine(c, 0.13, 0.2, 2)
    bar(c, s[0] + 0.147, 0.2, 4)
    c.caption = "argininosuccinate"

    # 4: fumarate leaves
    c = four
    room(c, 4, 0)
    p, _, s = ornithine(c, 0.13, 0.86, 2)
    bar(c, s[0] + 0.147, 0.86, 4)
    c.arrow((0.55, 0.7), (0.55, 0.46), width=1.1)
    bend(c, (1.27, 0.76), (1.27, 0.42), 0.05, width=0.9)
    bar(c, 1.11, 0.3, 4)
    c.text((1.27, 0.12), "fumarate")
    ornithine(c, 0.13, 0.2, 2)
    c.caption = "arginine"

    # 5: urea comes off
    c = five
    room(c, 5, 0)
    ornithine(c, 0.2, 0.74, 2)
    drop(c, 0.32, 1.06, 0.07)
    c.text((0.43, 1.12), "water", pos="right", gap=0)
    c.arrow((0.52, 0.6), (0.52, 0.34), width=1.1)
    ornithine(c, 0.2, 0.2)
    bend(c, (0.6, 0.56), (1.12, 0.48), 0.05, width=0.9)
    carbon(c, (1.33, 0.38))
    nitro(c, (1.33, 0.55))
    nitro(c, (1.5, 0.38), True)
    c.text((1.38, 0.17), "urea")
    c.caption = "urea leaves"

    # 6: back to the matrix
    c = six
    room(c, 6, 0.5)
    for y0, y1 in ((0, 0.48), (0.84, H)):
        c.segment((0.5 * W, y0), (0.5 * W, y1), color="membrane", width=3.2)
    ornithine(c, 0.98, 0.66)
    ornithine(c, 0.13, 0.66)
    bend(c, (1.18, 0.54), (0.42, 0.54), 0.0, width=1.2)
    c.text((0.41, 1.02), "matrix")
    c.text((1.25, 1.02), "cytosol")
    c.caption = "back to the matrix"
