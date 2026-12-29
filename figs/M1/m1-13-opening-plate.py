"""M1, Chapter 13, fig:m1-13-opening-plate. The hens of Batavia: ill on white rice, well on brown rice, and between them
the grain with the thin skin that makes the difference."""

from _m1_13 import bowl, hen, inch, lines
from bhb.figlib import BACK, figure, tint


def ground(c, x0, x1, y=0.0):
    c.path([(x0, y), (x1, y)], color="muted", width=0.8, layer=BACK)


@figure("m1-13-opening-plate", size=(5.29, 2.2), panels=3, share=True, ratios=(1, 1, 1),
        alt="A drawing in three parts. Left: a hen lies on its side beside a bowl of white rice. Middle: a grain of"
            " rice cut open, large, with a thin brown skin around a white inside and a small germ at one end. Right: a"
            " hen stands upright on a perch, with a bowl of brown rice below it.")
def draw(a, b, c):
    for p in (a, b, c):
        inch(p)
        p.path([(0.0, -0.06), (0.0, 1.5)], color=None)
    ground(a, 0.0, 1.66)
    hen(a, (0.52, 0.0), 0.74, down=True)
    bowl(a, (1.38, 0.0), 0.46)
    a.caption = "white rice"

    skin = [(0.10, 0.66), (0.26, 0.92), (0.62, 1.08), (1.04, 1.06), (1.40, 0.90), (1.56, 0.66), (1.40, 0.44), (1.04, 0.29),
            (0.62, 0.27), (0.26, 0.41)]
    inside = [(0.83 + (x - 0.83) * 0.925, 0.67 + (y - 0.67) * 0.84) for x, y in skin]
    b.spline(skin, closed=True, color="ink", width=0.8, fill=tint("energy", 0.25))
    b.spline(inside, closed=True, color="muted", width=0.5, fill=tint("series2", 0.94))
    b.spline([(0.18, 0.60), (0.26, 0.78), (0.40, 0.72), (0.44, 0.56), (0.34, 0.45), (0.24, 0.48)], closed=True, color="ink",
             width=0.7, fill=tint("series2", 0.45))
    lines(b, (1.10, 1.34), "brown skin", pos="center")
    b.path([(1.10, 1.24), (1.12, 1.045)], color="muted", width=0.7)
    lines(b, (0.92, 0.66), "white inside", pos="center")
    lines(b, (0.34, 0.08), "germ", pos="center")
    b.path([(0.34, 0.17), (0.33, 0.50)], color="muted", width=0.7)
    b.caption = "a grain, cut open"

    ground(c, 0.0, 1.66)
    for x in (0.10, 1.08):
        c.path([(x, 0.0), (x, 0.56)], color="membrane", width=2.4)
    c.path([(0.02, 0.56), (1.16, 0.56)], color="membrane", width=3.0)
    hen(c, (0.56, 0.59), 0.76)
    bowl(c, (1.40, 0.0), 0.46, rice="brown")
    c.caption = "brown rice"
