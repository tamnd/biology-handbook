"""F11, Chapter 10, fig:chapter-map. The place of the chapter in the volume and its six stops."""

from _f11_10 import CODE, door, hoodia, hx, mid, sheet, w  # noqa: F401
from bhb.figlib import figure, tint

PARTS = [("thinking", 0.88), ("people", 0.86), ("other living things", 1.34), ("safety and misuse", 1.36), ("acting", 0.82)]
STOPS = [("a plant and", "a people"), ("two", "patents"), ("a treaty",), ("a file",), ("data and", "a people"),
         ("a fair", "share")]
STEP = 0.885


@figure("f11-10-chapter-map", size=(w(1), 2.6), aspect="equal",
        alt="A bar of five parts: thinking, people, other living things, safety and misuse, acting. The third is filled "
            "and marked, you are here. Below it, a path of six stops, each with an icon: a plant and a people; two "
            "patents; a treaty; a file; data and a people; a fair share.")
def chapter_map(c):
    x, here = 0.015, 0
    for k, (name, width) in enumerate(PARTS):
        c.path([(x, 2.25), (x + width, 2.25), (x + width, 2.55), (x, 2.55)], closed=True, color="ink", width=1.0,
               fill=tint("ink", 0.75) if k == 2 else "white")
        mid(c, x + width / 2, 2.4, name)
        if k == 2:
            here = x + width / 2
        x += width
    c.path([(here - 0.09, 2.11), (here, 2.21), (here + 0.09, 2.11)], closed=True, color="ink", width=0.8, fill="ink")
    mid(c, here, 2.0, "you are here")
    y = 1.35
    xs = [0.45 + STEP * k for k in range(6)]
    c.segment((xs[0], 0.78), (xs[5], 0.78), color="muted", width=1.6)
    for k, x in enumerate(xs):
        c.circle((x, 0.78), 0.095, color="ink", width=1.0, fill="white")
        mid(c, x, 0.78, str(k + 1))
        for i, line in enumerate(STOPS[k]):
            mid(c, x, 0.52 - 0.165 * i, line)
    hoodia(c, xs[0], y - 0.22, 0.75)
    for d in (-0.19, 0.19):
        sheet(c, xs[1] + d, y, 0.95)
        c.segment((xs[1] + d - 0.12, y - 0.15), (xs[1] + d + 0.12, y + 0.15), color="ink", width=1.6)
        c.segment((xs[1] + d - 0.12, y + 0.15), (xs[1] + d + 0.12, y - 0.15), color="ink", width=1.6)
    sheet(c, xs[2], y + 0.02, 1.15, lines=2)
    c.circle((xs[2] + 0.1, y - 0.13), 0.085, color="ink", width=1.0, fill=tint("series5", 0.6))
    for d, s in zip((-0.24, -0.08, 0.08, 0.24), "ACGT"):
        c.path([(xs[3] + d - 0.075, y - 0.1), (xs[3] + d + 0.075, y - 0.1), (xs[3] + d + 0.075, y + 0.1),
                (xs[3] + d - 0.075, y + 0.1)], closed=True, color="ink", width=0.8, fill="white")
        c.text((xs[3] + d, y), s, pos="center", size="footnotesize")
    sheet(c, xs[4] - 0.16, y, 1.1)
    hx0 = xs[4] + 0.18
    c.path([(hx0 - 0.13, y - 0.21), (hx0 + 0.13, y - 0.21), (hx0 + 0.13, y - 0.02), (hx0 - 0.13, y - 0.02)], closed=True,
           color="ink", width=0.9, fill=tint("series1", 0.75))
    c.path([(hx0 - 0.17, y - 0.02), (hx0, y + 0.13), (hx0 + 0.17, y - 0.02)], closed=True, color="ink", width=0.9,
           fill=tint("series1", 0.5))
    door(c, xs[5], y - 0.18, 1.0)
