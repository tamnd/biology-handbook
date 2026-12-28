"""F2, Chapter 14, fig:opening-plate. The Carlsberg brewery, 1909: Sorensen names the pH scale."""

from _f2_14 import CODE, acid_colour, w
from _f2_kit import lines
from bhb.figlib import figure, tint

COAT, SKIN, BEER = "#fbfaf6", "#e9c9ae", "#ecc977"


def sleeve(c, pts):
    """An arm in a white sleeve along the points."""
    c.path(pts, width=11.5)
    c.path(pts, color=COAT, width=9.5)


def chemist(c, x, y):
    """A chemist behind a bench, seen from the front, with the middle of his chest at (x, y). His right arm holds a flask
    up on the right side of the picture, and his other hand is on a notebook."""
    c.polygon([(x - 0.34, y - 0.62), (x - 0.38, y + 0.18), (x - 0.27, y + 0.34), (x - 0.08, y + 0.42), (x + 0.08, y + 0.42),
               (x + 0.27, y + 0.34), (x + 0.38, y + 0.18), (x + 0.34, y - 0.62)], fill=COAT, width=1.1)
    c.polygon([(x - 0.08, y + 0.42), (x, y + 0.12), (x + 0.08, y + 0.42)], fill=tint("ink", 0.35), width=0.9)
    c.segment((x, y + 0.12), (x, y - 0.6), color="muted", width=0.8)
    c.polygon([(x - 0.07, y + 0.4), (x + 0.07, y + 0.4), (x + 0.07, y + 0.55), (x - 0.07, y + 0.55)], fill=SKIN, color=None)
    c.circle((x, y + 0.69), 0.185, fill=SKIN, width=1.1)
    c.spline([(x - 0.19, y + 0.72), (x - 0.15, y + 0.88), (x, y + 0.93), (x + 0.15, y + 0.88), (x + 0.19, y + 0.72),
              (x + 0.1, y + 0.8), (x - 0.08, y + 0.82)], closed=True, fill=tint("ink", 0.4), width=0.8)
    for k in (-1, 1):
        c.point((x + 0.07 * k, y + 0.71), color="ink", r=1.4)
    c.path([(x - 0.08, y + 0.6), (x, y + 0.635), (x + 0.08, y + 0.6)], color=tint("ink", 0.3), width=2.6)
    sleeve(c, [(x - 0.3, y + 0.2), (x - 0.42, y - 0.2), (x - 0.3, y - 0.42)])
    c.circle((x - 0.25, y - 0.46), 0.06, fill=SKIN, width=0.9)
    sleeve(c, [(x + 0.3, y + 0.2), (x + 0.56, y + 0.12), (x + 0.68, y + 0.42)])
    c.circle((x + 0.7, y + 0.52), 0.065, fill=SKIN, width=0.9)


def beer(c, x, y):
    """A flask of pale beer mash with the middle of its foot at (x, y)."""
    c.polygon([(x - 0.2, y), (x + 0.2, y), (x + 0.11, y + 0.22), (x - 0.11, y + 0.22)], fill=BEER, color=None)
    c.path([(x - 0.06, y + 0.48), (x - 0.06, y + 0.33), (x - 0.2, y), (x + 0.2, y), (x + 0.06, y + 0.33), (x + 0.06, y + 0.48)],
           width=1.1)


@figure("f2-14-opening-plate", size=(w(1), 3.0),
        alt="A scene in a brewery laboratory in Copenhagen about 1909. On the left a chemist in a white coat holds a"
            " flask of pale beer mash up to the light and reads a notebook. On the right a tall vertical strip stands"
            " for the scale he is about to name, marked pH from 0 at the bottom to 14 at the top, with a few homely"
            " liquids placed along it: lemon juice low down, pure water at the middle mark of 7, and soapy water high"
            " up. A caption under the strip reads one number for how acid a liquid is, and each step stands for ten"
            " times.")
def opening_plate(c):
    # a window that gives the light, the chemist, and the bench with the notebook
    c.polygon([(1.42, 0.95), (2.4, 0.95), (2.4, 2.2), (1.42, 2.2)], fill="#fdf3cf", width=1.1)
    c.segment((1.91, 0.95), (1.91, 2.2), width=0.9)
    c.segment((1.42, 1.6), (2.4, 1.6), width=0.9)
    chemist(c, 0.85, 1.02)
    beer(c, 1.63, 1.52)
    c.polygon([(0, 0.24), (2.6, 0.24), (2.6, 0.38), (0, 0.38)], fill="#b98f5f", width=1.0)
    c.polygon([(0.1, 0), (0.22, 0), (0.22, 0.24), (0.1, 0.24)], fill="#b98f5f", width=0.9)
    c.polygon([(2.38, 0), (2.5, 0), (2.5, 0.24), (2.38, 0.24)], fill="#b98f5f", width=0.9)
    c.polygon([(0.42, 0.38), (0.78, 0.38), (0.86, 0.52), (0.5, 0.52)], fill="white", width=0.9)
    c.segment((0.6, 0.38), (0.68, 0.52), width=0.8)
    c.text((1.3, -0.05), "Copenhagen, about 1909", pos="below")
    # the scale
    x, step = 3.75, 0.15
    for i in range(56):
        a = i / 4
        c.polygon([(x - 0.1, a * step), (x + 0.1, a * step), (x + 0.1, (a + 0.27) * step), (x - 0.1, (a + 0.27) * step)],
                  fill=acid_colour(a + 0.125), color=None)
    c.polygon([(x - 0.1, 0), (x + 0.1, 0), (x + 0.1, 14.03 * step), (x - 0.1, 14.03 * step)], width=1.0)
    c.label((x, 14 * step + 0.03), r"\mathrm{pH}", pos="above")
    for ph in (0, 7, 14):
        c.tick((x - 0.1, ph * step), (1, 0), length=3.0)
        c.text((x - 0.14, ph * step), str(ph), pos="left")
    for ph, words in ((2.4, "lemon juice"), (7, "pure water"), (10, "soapy water")):
        c.point((x, ph * step), color="ink", r=2.0)
        c.segment((x, ph * step), (x + 0.2, ph * step), width=0.8)
        c.text((x + 0.23, ph * step), words, pos="right")
    lines(c, (x + 0.15, -0.05), r"one number for how acid a liquid is,\\and each step stands for ten times", pos="below", gap=0,
          color="accent")
