"""G1, Chapter 16, fig:chapter-map. The six stops of the chapter: two for the claim, two for the genetics that
defeats it, and two for the history. Not to scale.
"""

import math

from _g1_16 import CODE, cloud, dot_grid, gavel, person, w  # noqa: F401
from bhb.figlib import figure, tint


def claim_icon(c, x, y):
    for dx in (-0.45, 0.0, 0.45):
        person(c, x + dx, y - 0.2, s=0.22, fill="white")
    c.arrow((x - 0.45, y + 0.2), (x - 0.45, y + 0.6), color="ink", width=0.9)
    c.arrow((x + 0.45, y + 0.6), (x + 0.45, y + 0.2), color="accent", width=0.9)


def tokens_icon(c, x, y):
    for dy in (0.42, 0.08):
        c.rounded_rect(x - 0.65, y + dy - 0.09, x - 0.35, y + dy + 0.09, 0.04, color="ink", width=0.9)
        c.arrow((x - 0.28, y + dy), (x + 0.35, y + 0.05 + 0.2 * dy), color="muted", width=0.7)
    cloud(c, x - 0.5, y - 0.28, 0.25, 0.14)
    c.arrow((x - 0.2, y - 0.25), (x + 0.35, y - 0.08), color="muted", width=0.7)
    c.polygon([(x + 0.4, y - 0.35), (x + 0.62, y - 0.35), (x + 0.62, y + 0.45), (x + 0.4, y + 0.45)],
              color="ink", width=0.9, fill=tint("ink", 0.5))


def hidden_icon(c, x, y):
    dot_grid(c, x, y, n=5, cell=0.24, ring=(2, 2), shaded=[(0, 1), (1, 4), (2, 0), (4, 3), (3, 1), (0, 3), (4, 0)])


def slow_icon(c, x, y):
    pts = [(x - 0.55 + 1.1 * i / 20, y + 0.15 + 0.25 * (1 - i / 20) ** 1.3) for i in range(21)]
    c.spline(pts, color="accent", width=1.3)
    c.path([(x - 0.6, y + 0.6), (x - 0.6, y - 0.4), (x + 0.6, y - 0.4)], color="muted", width=0.9)


def gavel_icon(c, x, y):
    gavel(c, x + 0.1, y + 0.05, s=1.1)


def stalk(c, foot, top):
    """One stalk of wheat from foot to top, with short grains along its last part."""
    (x0, y0), (x1, y1) = foot, top
    n = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    c.segment(foot, top, color="muted", width=1.0)
    for k in range(4):
        px, py = x1 - 0.09 * k * ux, y1 - 0.09 * k * uy
        for side in (-1, 1):
            c.segment((px, py), (px + 0.1 * ux - side * 0.08 * uy, py + 0.1 * uy + side * 0.08 * ux),
                      color="ink", width=1.0)


def wheat_icon(c, x, y):
    c.segment((x - 0.65, y - 0.4), (x + 0.65, y - 0.4), color="muted", width=0.9)
    stalk(c, (x - 0.5, y - 0.4), (x - 0.5, y + 0.45))
    # the broken ones: the upper part hangs from the break
    for dx, side in ((-0.15, 1), (0.42, 1)):
        c.segment((x + dx, y - 0.4), (x + dx, y + 0.2), color="muted", width=1.0)
        stalk(c, (x + dx, y + 0.2), (x + dx + side * 0.27, y - 0.2))


STOPS = [
    (1.0, claim_icon, ["What", "eugenics", "claimed"]),
    (3.0, tokens_icon, ["Traits", "are not", "tokens"]),
    (5.0, hidden_icon, ["Most", "copies", "are hidden"]),
    (7.0, slow_icon, ["Selection", "is slow"]),
    (9.0, gavel_icon, ["Sterilisation", "in the", "United States"]),
    (11.0, wheat_icon, ["Germany,", "and Lysenko"]),
]


@figure("g1-16-chapter-map", size=(w(0.9), 2.6), aspect="equal",
        alt="A path with six stops, left to right, each with a small icon. What eugenics claimed: two arrows, one up"
            " and one down, over a crowd. Traits are not tokens: many small genes and a block feeding one trait. Most"
            " copies are hidden: a grid with one dot ringed and several shaded. Selection is slow: a line that falls"
            " very gently. Sterilisation in the United States: a gavel. Germany, and Lysenko: a broken field of wheat."
            " The first two stops are the claim, the next two the genetics, the last two the history.")
def chapter_map(c):
    c.path([(0.4, 0), (11.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        icon(c, x, 0.75)
        for k, line in enumerate(title):
            c.text((x, -0.18 - 0.42 * k), line, pos="below", size="footnotesize")
    c.brace((0.3, 1.65), (3.7, 1.65), "the claim", math=False)
    c.brace((4.3, 1.65), (7.7, 1.65), "the genetics", math=False)
    c.brace((8.3, 1.65), (11.7, 1.65), "the history", math=False)
