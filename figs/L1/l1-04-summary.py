"""L1, Chapter 4, fig:l1-04-summary. The chapter in three pictures: the niche, the neighbours, and the map. No data."""

from _l1_04 import CODE, box, cross, oval, w, words  # noqa: F401
from bhb.figlib import figure, tint

LAND = {(1, 4): "d", (2, 4): "x", (3, 4): "g", (0, 3): "d", (1, 3): "d", (2, 3): "d", (3, 3): "x", (4, 3): "g",
        (0, 2): "g", (1, 2): "d", (2, 2): "d", (3, 2): "d", (4, 2): "x", (1, 1): "x", (2, 1): "d", (3, 1): "g"}


def plane(c):
    c.arrow((0, 0), (5.3, 0), color="ink", width=0.9)
    c.arrow((0, 0), (0, 5.3), color="ink", width=0.9)
    words(c, 2.6, -0.42, "temperature", color="mutedtext")
    words(c, -0.1, 5.65, "water", pos="right", color="mutedtext")


@figure("l1-04-summary", size=(w(1), 2.3), panels=3, cols=3, aspect="equal",
        alt="Three panels. Panel a, conditions: a square with the axes temperature and water, and a large oval labelled can"
            " live. Panel b, neighbours: the same oval, with a smaller shaded oval inside it labelled does live, an arrow"
            " labelled rivals and enemies that pushes on it, and a small part labelled partner that reaches out of the large"
            " oval. Panel c, the map: an island of squares, some with a dot, some with a cross and some grey, labelled seen,"
            " looked and hardly looked.")
def summary(a, b, c):
    for p in (a, b, c):
        p.view(-0.5, 6.1, -0.8, 6.1)
    for p in (a, b):
        plane(p)
    a.spline(oval(2.9, 2.5, 2.6, 1.75, 22), color="ink", width=1.4, closed=True, fill=tint("accent", 0.85))
    words(a, 2.9, 2.5, "can live")
    a.caption = "conditions"
    b.spline(oval(2.9, 2.5, 2.6, 1.75, 22), color="ink", width=1.4, closed=True, fill=tint("accent", 0.85))
    inner = [(0.62, 2.1), (1.1, 1.3), (0.85, 0.6), (1.25, 0.36), (1.85, 0.95), (3.0, 1.25), (3.85, 2.0), (3.6, 2.8),
             (2.4, 3.2), (1.1, 2.9)]
    b.spline(inner, color="ink", width=1.2, closed=True, fill=tint("accent", 0.45))
    words(b, 2.2, 2.15, "does live")
    b.arrow((4.95, 4.6), (3.7, 2.95), color="ink", width=1.6)
    words(b, 4.75, 5.75, "rivals and", "enemies", step=0.66)
    b.segment((1.4, 0.5), (3.2, 0.45), color="ink", width=0.6)
    words(b, 3.25, 0.45, "partner", pos="right")
    b.caption = "neighbours"
    for (i, j), kind in LAND.items():
        x, y = 0.55 + 0.9 * i, 1.1 + 0.9 * j
        box(c, x, x + 0.9, y, y + 0.9, width=0.7,
            fill={"d": tint("accent", 0.6), "x": "white", "g": tint("ink", 0.72)}[kind])
        if kind == "d":
            c.circle((x + 0.45, y + 0.45), 0.19, fill="ink", color=None)
        if kind == "x":
            cross(c, x + 0.45, y + 0.45, 0.2)
    c.circle((0.7, 1.3), 0.2, fill="ink", color=None)
    words(c, 1.05, 1.3, "seen", pos="right")
    cross(c, 0.7, 0.55, 0.2)
    words(c, 1.05, 0.55, "looked", pos="right")
    box(c, 0.48, 0.92, -0.42, 0.02, fill=tint("ink", 0.72), width=0.6)
    words(c, 1.05, -0.2, "hardly looked", pos="right")
    c.caption = "the map"
