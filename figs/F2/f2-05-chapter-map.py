"""F2, Chapter 5, fig:chapter-map. Six stops along the chapter: the scale of weakness, then the four forces, with
the hydrogen bond and DNA given the most room."""

from _f2_05 import CODE, w
from _f2_kit import chapter_map as stops
from bhb.figlib import figure, tint


def stack(c, col):
    for k in range(5):
        c.segment((-0.55, 0.3 * k - 0.6), (0.55, 0.3 * k - 0.6), color=col, width=1.4, dash="dotted")


def two_waters(c, col):
    for x, way in ((-0.62, 1), (0.45, 1)):
        for h in ((x + way * 0.42, 0), (x - 0.1, -0.42)) if x < 0 else ((x + 0.28, 0.35), (x + 0.28, -0.35)):
            c.segment((x, 0), h, color=col, width=0.9)
            c.circle(h, 0.13, color=col, width=0.8, fill="white")
        c.circle((x, 0), 0.23, color=col, width=0.9, fill=tint("ink", 0.8))
    c.segment((-0.04, 0), (0.2, 0), color=col, width=1.4, dash="dotted")


def zip_open(c, col):
    for s in (-1, 1):
        c.spline([(s * 0.3, -0.85), (s * 0.3, -0.3), (s * 0.32, 0.05), (s * 0.5, 0.4), (s * 0.75, 0.8)], color=col,
                 width=1.3)
    for y in (-0.7, -0.45, -0.2, 0.05):
        c.segment((-0.3, y), (0.3, y), color=col, width=0.8)


def plus_minus(c, col):
    for x, sign in ((-0.42, "+"), (0.42, "\u2212")):
        c.circle((x, 0), 0.33, color=col, width=0.9)
        c.text((x, 0), sign, pos="center")


def fit(c, col):
    for top, gap in ((True, 0.08), (False, -0.08)):
        edge = [(-0.75, 0.1), (-0.45, -0.18), (-0.1, 0.2), (0.25, -0.18), (0.75, 0.1)]
        y = 0.62 if top else -0.62
        c.polygon([(x, v + gap) for x, v in edge] + [(0.75, y), (-0.75, y)], color=col, width=0.9,
                  fill=tint("ink", 0.8 if top else 0.95))


def drop(c, col):
    c.circle((0, 0), 0.42, fill=tint("membrane", 0.4), color=col, width=1.0)
    for x, y in ((-0.75, 0.3), (-0.7, -0.4), (-0.25, 0.75), (0.35, 0.72), (0.78, 0.2), (0.62, -0.5), (0.0, -0.78)):
        c.circle((x, y), 0.08, fill=tint("water", 0.4), color=None)


STOPS = [(r"Weak but\\many", stack), (r"The hydrogen\\bond", two_waters), (r"DNA holds\\and opens", zip_open),
         ("Charge", plus_minus), (r"Van der\\Waals", fit), (r"The push of\\water", drop)]


@figure("f2-05-chapter-map", size=(w(1), 1.6),
        alt="A path with six stops, left to right, each with a small icon. Weak but many, a stack of small bonds. The"
            " hydrogen bond, two water molecules joined by a dotted line. DNA holds and opens, a short ladder half"
            " unzipped. Charge, a plus and a minus sign. Van der Waals, two shapes that fit closely. The push of"
            " water on oil, a drop of oil beading up in water.")
def chapter_map(c):
    stops(c, STOPS)
