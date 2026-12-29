"""M1, Chapter 15, fig:m1-15-pepsinogen-steps. Pepsinogen in acid: the charges go, the pro part lifts out, two cuts, and
the open cleft holds a chain of food."""

from _m1_15 import PRO, body, inch, lines, sign
from bhb.figlib import BACK, LABEL, MARK, figure, tint

PANELS = 4


def strand(c, way, color=PRO, width=4.0):
    c.spline(way, color=color, width=width, cap="round", layer=MARK)


def frame(c):
    inch(c)
    for p in ((-0.58, -0.62), (0.58, 1.0)):
        c.circle(p, 0.001, color="white", width=0.1, layer=BACK)
    body(c, (0, -0.15), w=1.14, h=0.9, cleft=0.32, k=0.6, depth=0.40)


@figure("m1-15-pepsinogen-steps", size=(5.29, 2.45), panels=PANELS, share=True, ratios=(1, 1, 1, 1),
        alt="Four panels with a plum body that has a cleft at the top. One: an orange strand with three plus signs lies"
            " in the cleft, held by minus signs of the body. Two: the minus signs are gone, small discs marked H sit"
            " there, and the orange strand has lifted out. Three: the strand is cut at two places, marked 16 and 44."
            " Four: two orange pieces drift away, and the cleft holds a grey chain.")
def draw(one, two, three, four):
    for c in (one, two, three, four):
        frame(c)
    low = ((-0.25, -0.13), (0.0, -0.30), (0.25, -0.13))
    strand(one, [(-0.50, 0.55), (-0.32, 0.38), (-0.18, 0.09), (0.0, -0.03), (0.18, 0.09), (0.26, 0.30), (0.36, 0.44), (0.46, 0.38), (0.47, 0.18)])
    for p in ((-0.18, 0.09), (0.0, -0.03), (0.18, 0.09)):
        sign(one, p, "+")
    for p in low:
        sign(one, p, "-")
    up = [(-0.50, 0.55), (-0.32, 0.62), (-0.18, 0.72), (0.0, 0.76), (0.18, 0.72), (0.36, 0.60), (0.47, 0.42), (0.47, 0.18)]
    for c in (two, three):
        strand(c, up)
        for p in ((-0.18, 0.72), (0.0, 0.76), (0.18, 0.72)):
            sign(c, p, "+")
        for p in low:
            c.circle(p, 0.075, fill="white", color="ink", width=0.6, layer=MARK)
            c.label(p, r"\mathrm{H}", pos="center")
    for (x, y), (dx, dy) in (((-0.32, 0.62), (-0.05, 0.10)), ((0.475, 0.35), (0.10, 0.0))):
        three.path([(x - dx, y - dy), (x + dx, y + dy)], color="white", width=3.4, layer=MARK)
        three.path([(x - 1.5 * dx, y - 1.5 * dy), (x + 1.5 * dx, y + 1.5 * dy)], color="ink", width=1.2, dash="dashed",
                   layer=LABEL)
    lines(three, (-0.395, 0.79), "16", pos="above", gap=0)
    lines(three, (0.31, 0.35), "44", pos="left", gap=0)
    strand(four, [(-0.54, 0.62), (-0.44, 0.72), (-0.34, 0.70)])
    strand(four, [(-0.08, 0.80), (0.08, 0.88), (0.24, 0.80), (0.36, 0.64)])
    four.arrow((-0.44, 0.80), (-0.44, 0.98), color="muted", width=0.9)
    four.arrow((0.36, 0.80), (0.48, 0.96), color="muted", width=0.9)
    strand(four, [(-0.56, 0.40), (-0.32, 0.30), (-0.16, 0.05), (0.0, -0.02), (0.16, 0.05), (0.32, 0.30), (0.56, 0.40)],
           color=tint("ink", 0.45))
    for c, word in ((one, "neutral"), (two, "acid"), (three, "cuts"), (four, "at work")):
        c.caption = word
