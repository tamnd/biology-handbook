"""F9, Chapter 1, fig:f9-01-herbal-page. How a page of the book of 1552 is built: a scheme after the description of Tucker and
Janick (2020), with signs that stand on different pages. It is not a copy of a page."""

from _f9_01 import CODE, GREY, Pen, ant, rect, w, waves, words  # noqa: F401
from bhb.figlib import figure

L, R = 4.75, 11.15


def leaf(c, x, y, s, a, fill=GREY):
    Pen(c, x, y, s, a).shape([(0, 0), (0.45, 0.24), (1.0, 0), (0.45, -0.24)], fill=fill, width=0.8)


def roots(c, x, y):
    for u in (-0.42, -0.15, 0.15, 0.42):
        c.spline([(x, y), (x + u * 0.6, y - 0.22), (x + u, y - 0.5)], width=0.8)


def flower(c, x, y, r=0.17):
    for a in range(0, 360, 72):
        Pen(c, x, y, r * 2, a).shape([(0.1, 0), (0.55, 0.3), (1.0, 0), (0.55, -0.3)], fill="white", width=0.7)
    c.circle((x, y), r * 0.45, color="ink", fill="ink", width=0.4)


@figure("f9-01-herbal-page", size=(w(1), 3.4), aspect="equal",
        alt="The layout of one page with notes. Three plants in outline stand in a row at the top, each with a bar for its"
            " Nahuatl name. One has water at its roots and one has ants. Below are a bar for the name of the illness and"
            " grey lines for the Latin text.")
def page(c):
    c.view(0, 15.87, 0, 10.2)
    rect(c, L, 0.15, R, 10.05, width=1.3)
    xs, g = (5.85, 7.95, 10.05), 5.55
    for x, wd in zip(xs, (1.5, 1.2, 1.6)):
        rect(c, x - wd / 2, 9.3, x + wd / 2, 9.52, fill="accent", color="accent", width=0.4)
    # a water plant, a plant from an ant hill, and a third one
    x = xs[0]
    c.segment((x, g), (x, 8.3), width=1.3)
    for y, a, s in ((6.2, 35, 0.85), (6.5, 145, 0.85), (7.2, 40, 0.75), (7.5, 140, 0.75)):
        leaf(c, x, y, s, a)
    flower(c, x, 8.45)
    roots(c, x, g)
    waves(c, x - 0.85, x + 0.85, 4.98, 4, h=0.07, color="ink")
    waves(c, x - 0.85, x + 0.85, 4.76, 4, h=0.07, color="ink")
    x = xs[1]
    for u in (-0.55, 0, 0.55):
        c.spline([(x, g), (x + u * 0.5, 6.8), (x + u, 8.2)], width=1.1)
        flower(c, x + u, 8.4, 0.14)
        for t, a in ((0.45, 60), (0.7, 120)):
            leaf(c, x + u * t, g + 2.65 * t, 0.42, a)
    roots(c, x, g)
    for u, v, a in ((-0.62, 4.85, 10), (0.02, 4.72, -8), (0.62, 4.9, 15)):
        ant(c, x + u, v, 0.27, a)
    x = xs[2]
    c.spline([(x, g), (x + 0.15, 6.6), (x - 0.1, 7.6), (x + 0.05, 8.7)], width=1.3)
    for y, dx in ((6.3, 0.12), (7.0, 0.06), (7.7, -0.1), (8.3, -0.02)):
        for a in (15, 165):
            leaf(c, x + dx, y, 0.72, a)
    roots(c, x, g)
    rect(c, L + 0.4, 3.75, L + 3.4, 3.97, fill="ink", color="ink", width=0.4)
    for k in range(8):
        c.segment((L + 0.4, 3.3 - 0.36 * k), (R - (0.4 if k < 7 else 2.9), 3.3 - 0.36 * k), color="muted", width=1.6)
    for y, lines, x1 in ((9.41, ["name in Nahuatl,", "in red"], 5.02), (7.1, ["plant"], 5.05), (3.86, ["illness"], 5.08),
                         (2.05, ["use, in Latin"], 5.08)):
        words(c, 3.75, y, lines, 0.5, pos="left")
        c.segment((3.85, y), (x1, y), color="muted", width=0.7)
    words(c, 12.0, 6.75, ["ants: it grows", "at an ant hill"], 0.5, pos="right")
    c.path([(11.9, 6.5), (11.4, 6.5), (11.4, 4.88), (8.95, 4.88)], color="muted", width=0.7)
    words(c, 12.0, 3.4, ["water: it grows", "in wet ground"], 0.5, pos="right")
    c.path([(11.9, 3.4), (11.4, 3.4), (11.4, 4.4), (5.85, 4.4), (5.85, 4.66)], color="muted", width=0.7)
