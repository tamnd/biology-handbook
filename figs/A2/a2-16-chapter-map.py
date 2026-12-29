"""A2, Chapter 16, fig:a2-16-chapter-map. The way through the chapter: one breath, three days, and how bodies differ."""

from _a2_16 import AIR, GREY, SHADE, closed, head, oval, say, w
from _a2_body import Body
from bhb.figlib import figure, tint

W, H = w(1), 3.0


def box(c, x0, y0, x1, y1, n, fill="white"):
    c.rounded_rect(x0, y0, x1, y1, 0.08, color="ink", width=0.9, fill=fill)
    c.circle((x0, y1), 0.12, fill=SHADE, color="ink", width=0.8)
    c.text((x0, y1), str(n))


@figure("a2-16-chapter-map", size=(W, H), aspect="equal",
        alt="A map with five numbered boxes in three groups. One breath: 1 from the air to a leg muscle, with a small picture of two lungs. Three days, one above the "
            "other: 2 a long run with a shoe, 3 a fever with a thermometer, 4 a day without food with an empty plate. Bodies differ: 5 with a row of dots. Arrows lead "
            "from the first group to the three days and from there to the last group.")
def way(c):
    c.view(0, W, 0, H)
    head(c, 0.80, H - 0.14, "One breath"); head(c, 2.70, H - 0.14, "Three days"); head(c, 4.52, H - 0.14, "Bodies differ")
    box(c, 0.16, 0.72, 1.44, 2.18, 1, fill=None)
    b = Body(c, view="front", at=(0.80, 1.62), s=0.0027, about=(0, 1320))
    b.draw("chest/lung", fill=AIR, width=0.8); b.draw("chest/trachea", fill="white", width=0.7)
    say(c, 0.80, 1.08, "from the air"); say(c, 0.80, 0.90, "to a leg muscle")
    for i, (n, t) in enumerate(((2, "a long run"), (3, "a fever"), (4, "no food"))):
        y = 2.16 - 0.80 * i
        box(c, 1.98, y - 0.31, 3.48, y + 0.31, n)
        say(c, 2.72, y, t, pos="right")
    c.polygon(closed((2.14, 2.05), (2.14, 2.30), (2.24, 2.33), (2.34, 2.24), (2.52, 2.15), (2.60, 2.09), (2.60, 2.02), (2.14, 2.02)), fill=tint("accent", 0.55), color="ink", width=0.9)
    c.path([(2.13, 2.05), (2.61, 2.05)], width=0.9)
    for x, y in ((2.32, 2.20), (2.39, 2.165), (2.46, 2.13)):
        c.segment((x, y), (x + 0.05, y + 0.075), width=0.9)
    c.rounded_rect(2.33, 1.22, 2.41, 1.56, 0.04, color="ink", width=0.8, fill="white")
    c.circle((2.37, 1.19), 0.07, fill="accent", color="ink", width=0.8)
    c.segment((2.37, 1.20), (2.37, 1.46), color="accent", width=2.2)
    c.polygon(oval(2.37, 0.56, 0.20), fill="white", color="ink", width=0.9)
    c.polygon(oval(2.37, 0.56, 0.12), fill=None, color=GREY, width=0.7)
    c.segment((2.11, 0.40), (2.11, 0.72), width=1.1)
    c.segment((2.64, 0.40), (2.64, 0.72), width=1.5)
    box(c, 3.98, 0.95, 5.12, 1.95, 5)
    for i, k in enumerate((1, 2, 3, 2, 1, 0, 1)):
        for j in range(k):
            c.circle((4.16 + 0.13 * i, 1.33 + 0.13 * j), 0.052, fill=tint("accent", 0.35), color="ink", width=0.5)
    c.segment((4.06, 1.26), (5.04, 1.26), width=0.7)
    say(c, 4.55, 1.10, "many dots")
    c.arrow((1.50, 1.45), (1.90, 1.45), color="ink", width=1.4)
    c.arrow((3.54, 1.45), (3.92, 1.45), color="ink", width=1.4)
