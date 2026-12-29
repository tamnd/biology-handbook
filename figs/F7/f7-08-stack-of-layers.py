"""F7, Chapter 8, fig:f7-08-stack-of-layers. Three equal layers halve the light three times."""

from _f7_08 import CODE, GLASS, LAMP, Chart, head, inch, say, water  # noqa: F401
from bhb.figlib import figure

STEP = 0.30103


@figure(
    "f7-08-stack-of-layers",
    size=(5.29, 3.5),
    alt=(
        "Upper part: a beam of light runs from left to right through three equal blue layers. The beam gets half as "
        "wide in each layer, and the shares 1, 1/2, 1/4 and 1/8 stand over it. Lower left: four bars with the heights "
        "1, 0.5, 0.25 and 0.125, which fall in a curve. Lower right: four points at 0, 0.30, 0.60 and 0.90 on a "
        "straight line."
    ))
def stack_of_layers(c):
    inch(c)
    y, h, x0 = 2.75, 0.44, 0.85
    c.polygon([(0.05, y - h / 2), (x0, y - h / 2), (x0, y + h / 2), (0.05, y + h / 2)], fill=LAMP, color=LAMP, width=0.2)
    for k in range(3):
        a, b = x0 + 1.18 * k, x0 + 1.18 * k + 0.62
        ha, hb = h / 2**k, h / 2 ** (k + 1)
        c.rounded_rect(a, y - 0.36, b, y + 0.36, 0.02, fill=water(STEP), color=GLASS, width=1.1)
        c.polygon([(a, y - ha / 2), (b, y - hb / 2), (b, y + hb / 2), (a, y + ha / 2)], fill="#C9B54A", color="#C9B54A", width=0.2)
        c.polygon([(b, y - hb / 2), (b + 0.56, y - hb / 2), (b + 0.56, y + hb / 2), (b, y + hb / 2)], fill=LAMP, color=LAMP, width=0.2)
        say(c, (a + b) / 2, y - 0.5, f"layer {k + 1}")
    for x, s in ((0.42, "1"), (1.75, r"\tfrac12"), (2.93, r"\tfrac14"), (4.11, r"\tfrac18")):
        c.label((x, y + 0.5), s, pos="center")
    say(c, 4.72, y, "light out")
    left = Chart(c, (0.4, 0.42), 1.75, 1.25, (-0.5, 3.5), (0, 1))
    left.axes((0, 1, 2, 3), (0, 0.5, 1), "layers", "share of light left")
    right = Chart(c, (3.15, 0.42), 1.75, 1.25, (-0.5, 3.5), (0, 1))
    right.axes((0, 1, 2, 3), (0, 0.3, 0.6, 0.9), "layers", "power of ten that is lost")
    for k in range(4):
        (xa, ya), (xb, yb) = left(k - 0.3, 0), left(k + 0.3, 0.5**k)
        c.rounded_rect(xa, ya, xb, yb, 0.005, fill=LAMP, color="ink", width=0.8)
        c.point(right(k, STEP * k), r=2.6)
    c.segment(right(0, 0), right(3.35, 3.35 * STEP), color="accent", width=1.2)
