"""C1, Chapter 1, fig:chapter-map. The path of the chapter: six stops in time, from the first cell seen to a slide of

your own. Not to scale.
"""

from _c1_kit import inches, lines
from _c1_01 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


def box_icon(c, x, y, s=0.16):
    for i in (0, 1):
        for j in (0, 1):
            c.rounded_rect(x + i * s - s, y + j * s - s, x + i * s, y + j * s, s * 0.18)


def lens_microscope(c, x, y):
    c.rounded_rect(x - 0.12, y - 0.28, x + 0.12, y + 0.28, 0.05)
    c.circle((x, y + 0.08), 0.07)


def dividing(c, x, y):
    c.circle((x - 0.1, y), 0.17)
    c.circle((x + 0.1, y), 0.17)


def blur_dots(c, x, y):
    c.circle((x - 0.1, y), 0.11, fill=tint("ink", 0.18), color=None)
    c.circle((x + 0.1, y), 0.11, fill=tint("ink", 0.18), color=None)


def beam(c, x, y):
    c.arrow((x, y + 0.28), (x, y - 0.26))
    c.arc((x, y), 0.22, 200, 340)
    c.arc((x, y), 0.22, 20, 160)


def drop(c, x, y, color="ink"):
    pts = [(x, y + 0.28), (x + 0.18, y - 0.05), (x + 0.1, y - 0.22), (x - 0.1, y - 0.22),
           (x - 0.18, y - 0.05), (x, y + 0.28)]
    c.spline(pts, color=color, width=1.4, closed=True)


STOPS = [
    (box_icon, "1665", "The cork\\\\and the\\\\word"),
    (lens_microscope, "1677", "The little\\\\animals"),
    (dividing, "1838 to 1858", "Every cell\\\\from\\\\a cell"),
    (blur_dots, "1873", "Why the\\\\light stops"),
    (beam, "1931", "Seeing the\\\\very small"),
    (drop, "today", "A first\\\\look"),
]


@figure("c1-01-chapter-map", size=(w(0.9), 2.0), alt="A path with six stops, left to right, each with a year and a small icon. The cork and the word, 1665, a"
            " box pattern. The little animals, 1677, a single-lens microscope. Every cell from a cell, 1838 to 1858,"
            " two cells. Why the light stops, 1873, two blurred dots. Seeing the very small, 1931, an electron beam."
            " A first look, today, a drop of water, hung a little below the line.")
def chapter_map(c):
    inches(c, w(0.9), 2.0)
    y = 0.85
    xs = [0.4 + 0.765 * k for k in range(6)]
    end = xs[-1]
    c.path([(0.05, y), (end - 0.12, y), (end - 0.035, y - 0.035), (end, y - 0.12), (end, y - 0.33)], color="muted",
           width=1.2, arrow="->")
    for x, (icon, year, title) in zip(xs, STOPS, strict=True):
        last = year == "today"
        py = y - 0.38 if last else y
        c.point((x, py), color="accent" if last else "ink", r=2.2)
        if last:
            icon(c, x, y + 0.6, "accent")
        else:
            icon(c, x, y + 0.6)
        c.text((x, y + 0.08), year, pos="above", color="accent" if last else "mutedtext")
        lines(c, (x, py - 0.08), title, pos="below")
