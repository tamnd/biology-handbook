"""F9, Chapter 3, fig:f9-03-chapter-map. The six stops of the chapter. Not to scale."""

from _f9_03 import CODE, bee, chair, cup, flea, lens_plate, sheet, w, words  # noqa: F401
from bhb.figlib import figure


def book(c, x, y):
    for s in (-1, 1):
        c.polygon([(x, y - 0.45), (x + 0.98 * s, y - 0.35), (x + 0.98 * s, y + 0.55), (x, y + 0.45)], fill="white", width=1.0)
    flea(c, x + 0.5, y + 0.12, 0.5)
    for k in range(4):
        c.segment((x - 0.82, y + 0.34 - 0.18 * k), (x - 0.18, y + 0.28 - 0.18 * k), color="muted", width=0.8)


def papers(c, x, y):
    for k in (2, 1, 0):
        sheet(c, x - 0.2 + 0.2 * k, y - 0.05 + 0.12 * k, 0.85, 1.05, sign="accent")


STOPS = [(book, ["Large pictures"]), (lambda c, x, y: lens_plate(c, x, y - 0.02, 0.85), ["One lens"]),
         (lambda c, x, y: cup(c, x, y - 0.5, 1.0), ["Pepper water"]), (papers, ["Five papers"]),
         (lambda c, x, y: bee(c, x + 0.12, y, 1.0, 1.25), ["The queen bee"]), (lambda c, x, y: chair(c, x, y - 0.12, 0.9), ["The silence"])]


@figure("f9-03-chapter-map", size=(w(1), 2.5), aspect="equal",
        alt="A path with six numbered stops, each with an icon and a title. Large pictures: a book with a flea. "
            "One lens: a plate with a lens. Pepper water: a cup. Five papers: a stack of signed sheets, in red. "
            "The queen bee: a bee. The silence: an empty chair.")
def chapter_map(c):
    c.view(0, 15.87, 0, 7.5)
    c.path([(0.4, 3.75), (15.5, 3.75)], color="muted", width=1.2, arrow="->")
    for k, (icon, title) in enumerate(STOPS):
        x = 1.55 + 2.5 * k
        up = k % 2 == 0
        c.circle((x, 3.75), 0.34, color="accent" if k == 3 else "ink", width=1.1, fill="white")
        c.text((x, 3.75), str(k + 1), pos="center", size="footnotesize", color="ink")
        icon(c, x, 5.2 if up else 2.35)
        words(c, x, 6.6 if up else 0.95, title)
