"""F9, Chapter 3, fig:f9-03-letter-path. The people between the lens in Delft and the reader in London. Not to scale."""

from _f9_03 import CODE, animal, box, lens_plate, rect, sheet, w, words  # noqa: F401
from bhb.figlib import figure, tint

WIDE, GAP, Y, HIGH = 2.65, 0.6, 3.2, 1.95
XS = [0.12 + WIDE / 2 + k * (WIDE + GAP) for k in range(5)]
BOXES = [(["Leeuwenhoek", "looks, writes", "Dutch"], "ink"), (["draughtsman,", "no name"], "accent"),
         (["a translator", "into Latin,", "no name"], "accent"), (["Oldenburg:", "English,", "cuts half"], "ink"),
         (["the reader,", "1677"], "ink")]


def drawing(c, x, y):
    rect(c, x - 0.6, y - 0.6, x + 0.6, y + 0.6, width=1.0)
    animal(c, x + 0.12, y + 0.15, 25, r=0.2, fill=tint("ink", 0.6), color="ink")
    animal(c, x + 0.2, y - 0.32, 160, r=0.1, fill=tint("ink", 0.6), color="ink")


def book(c, x, y):
    for s in (-1, 1):
        c.polygon([(x, y - 0.5), (x + 0.85 * s, y - 0.38), (x + 0.85 * s, y + 0.5), (x, y + 0.38)], fill="white", width=1.0)
        for k in range(4):
            a, b = sorted((x + 0.14 * s, x + 0.7 * s))
            t = 0.03 * s
            c.segment((a, y + 0.24 - t - 0.17 * k), (b, y + 0.24 + t - 0.17 * k), color="muted", width=0.8)


@figure("f9-03-letter-path", size=(w(1), 2.15), aspect="equal",
        alt="Five equal boxes joined by arrows. Leeuwenhoek looks and writes Dutch. A draughtsman without a name "
            "and a translator into Latin without a name have red outlines. Oldenburg puts it into English and "
            "cuts half. The last box is the reader of 1677. The first three stand over the word Delft, the last "
            "two over London.")
def letter_path(c):
    c.view(0, 15.87, 0, 6.45)
    for x, (lines, col) in zip(XS, BOXES):
        box(c, x, Y, WIDE, HIGH, lines, color=col, width=1.6 if col == "accent" else 1.1)
    for a, b in zip(XS, XS[1:]):
        c.arrow((a + WIDE / 2 + 0.08, Y), (b - WIDE / 2 - 0.08, Y), color="ink", width=1.1)
    lens_plate(c, XS[0], 5.3, 0.85)
    drawing(c, XS[1], 5.3)
    sheet(c, XS[2], 5.3, 1.05, 1.35)
    sheet(c, XS[3], 5.3, 1.05, 1.35)
    c.segment((XS[3] - 0.7, 5.25), (XS[3] + 0.7, 5.25), color="ink", width=1.0, dash="dashed")
    book(c, XS[4], 5.3)
    for i, j, name in ((0, 2, "Delft"), (3, 4, "London")):
        a, b = XS[i] - WIDE / 2, XS[j] + WIDE / 2
        c.path([(a, 1.65), (a, 1.4), (b, 1.4), (b, 1.65)], color="muted", width=1.1)
        words(c, (a + b) / 2, 0.8, [name], color="ink")
