"""M1, Chapter 15, fig:m1-15-summary. Three switches, off above and on below."""

from _m1_15 import ENZ, PRO, SUB, body, inch, lines, phosphate
from bhb.figlib import BACK, FILL, MARK, figure, tint

TOP, LOW = 2.05, 0.45


def pair(c, y, d, k):
    """Two blocks that hold each other: d is half the gap between them. A notch in the side is the second place."""
    for s in (-1, 1):
        q = [(-0.46, 0.0), (0.46, 0.0), (0.46, 0.13), (0.34, 0.18), (0.34, 0.22), (0.46, 0.27), (0.42, 0.36),
             (0.12, 0.38), (0.0, 0.26), (-0.12, 0.38), (-0.42, 0.36), (-0.46, 0.22)]
        c.path([(x, y + s * (d + v)) for x, v in q], closed=True, color=ENZ, width=0.9, fill=tint(ENZ, k), layer=FILL)


def tail(c, y, held):
    c.spline([(p, y + q) for p, q in ((-0.48, -0.05), (-0.42, 0.20), (-0.1, 0.27), (0.24, 0.25), (0.48, 0.06),
              (0.42, -0.24), (0.0, -0.36), (-0.40, -0.30))], closed=True, color=ENZ, width=0.9,
             fill=tint(ENZ, 0.55 if held else 0.85), layer=FILL)
    way = ((-0.36, 0.12), (-0.44, 0.36), (-0.24, 0.38), (-0.10, 0.16), (0.06, 0.0)) if held else \
        ((-0.36, 0.12), (-0.44, 0.36), (-0.30, 0.47), (-0.12, 0.41), (0.06, 0.52))
    pts = [(p, y + q) for p, q in way]
    c.spline(pts, color="white", width=4.4, cap="round", layer=MARK)
    c.spline(pts, color=ENZ, width=2.4, cap="round", layer=MARK)
    if held:
        phosphate(c, (0.10, y - 0.03))


@figure("m1-15-summary", size=(5.29, 3.4), panels=3, share=True, ratios=(1, 1, 1),
        alt="Three columns, each with an enzyme that is off above and on below. A molecule at a second place: a tight"
            " pair of plum blocks above, a stretched pair below, with arrows in both directions. A phosphate: a plum"
            " shape with a loose tail above and the tail held by a disc marked P below, with arrows in both"
            " directions. A cut: a plum shape with an orange strand in its cleft above and the open cleft below, with"
            " an arrow in one direction.")
def draw(one, two, three):
    for c in (one, two, three):
        inch(c)
        for p in ((-0.78, -0.02), (0.78, 2.60)):
            c.circle(p, 0.001, color="white", width=0.1, layer=BACK)
    pair(one, TOP, 0.0, 0.85)
    for s in (-1, 1):
        one.circle((0.41, TOP + s * 0.20), 0.055, fill=tint(PRO, 0.3), color="ink", width=0.6, layer=MARK)
    pair(one, LOW, 0.10, 0.55)
    for s in (-1, 1):
        one.circle((0.0, LOW + s * 0.45), 0.062, fill=tint(SUB, 0.3), color="ink", width=0.6, layer=MARK)
    tail(two, TOP, False)
    tail(two, LOW, True)
    for y, k in ((TOP, 0.85), (LOW, 0.55)):
        body(three, (0, y), w=0.96, h=0.8, cleft=0.26, k=k, depth=0.36)
    three.spline([(-0.46, TOP + 0.50), (-0.28, TOP + 0.36), (-0.15, TOP + 0.12), (0.0, TOP + 0.05), (0.15, TOP + 0.12),
                  (0.26, TOP + 0.36), (0.36, TOP + 0.36), (0.38, TOP + 0.15)], color=PRO, width=4.0, cap="round",
                 layer=MARK)
    high, low = TOP - 0.52, LOW + 0.62
    for c in (one, two):
        c.arrow((-0.07, high), (-0.07, low), color="ink", width=1.2)
        c.arrow((0.07, low), (0.07, high), color="ink", width=1.2)
    three.arrow((0, high), (0, low), color="ink", width=1.2)
    lines(one, (-0.52, TOP), "off", pos="left", gap=0)
    lines(one, (-0.52, LOW), "on", pos="left", gap=0)
    for c, word in ((one, "a second place"), (two, "a phosphate"), (three, "a cut")):
        c.caption = word
