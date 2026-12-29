"""F9, Chapter 7, fig:f9-07-chapter-map. The six stops of the chapter. Not to scale."""

from _f9_07 import CODE, bottle, rect, rod, sheet, w, words  # noqa: F401
from bhb.figlib import figure


def pile(c, x, y):
    for k in range(5):
        sheet(c, x - 0.24 + 0.12 * k, y - 0.2 + 0.1 * k, 0.75, 0.95, lines=4 if k == 4 else 0)


def three(c, x, y):
    for k in (-1, 0, 1):
        sheet(c, x + 0.72 * k, y, 0.58, 0.85)


def bars(c, x, y):
    for k, d in enumerate((-0.04, 0.03, -0.02, 0.05, 0.0)):
        rect(c, x - 0.75 + 0.32 * k, y - 0.5, x - 0.53 + 0.32 * k, y + 0.3 + d, fill="accent", width=0.8)
    c.segment((x - 0.95, y + 0.3), (x + 0.95, y + 0.3), color="ink", width=1.0, dash="dashed")
    c.segment((x - 0.95, y - 0.5), (x + 0.95, y - 0.5), color="ink", width=0.9)


def scales(c, x, y):
    c.segment((x, y - 0.55), (x, y + 0.55), color="ink", width=1.4)
    c.segment((x - 0.35, y - 0.55), (x + 0.35, y - 0.55), color="ink", width=1.8)
    c.segment((x - 0.7, y + 0.38), (x + 0.7, y + 0.52), color="ink", width=1.4)
    for sx, yy in ((-0.7, 0.38), (0.7, 0.52)):
        for d in (-0.24, 0.24):
            c.segment((x + sx, y + yy), (x + sx + d, y + yy - 0.5), color="muted", width=0.8)
        c.polygon([(x + sx - 0.3, y + yy - 0.5), (x + sx + 0.3, y + yy - 0.5), (x + sx + 0.18, y + yy - 0.66),
                   (x + sx - 0.18, y + yy - 0.66)], fill="light", width=0.9)


def pair(c, x, y):
    rod(c, x - 0.2, y, 1.1, wd=0.24)
    rod(c, x + 0.24, y - 0.35, 0.4, wd=0.24, fill="accent")


def flies(c, x, y):
    bottle(c, x, y - 0.65, 1.35, flies=5)


STOPS = [(pile, ["Forty reprints"]), (three, ["Three papers"]), (bars, ["Too good"]), (scales, ["The answers"]),
         (pair, ["The small", "chromosome"]), (flies, ["The room", "of flies"])]


@figure("f9-07-chapter-map", size=(w(1), 2.5), aspect="equal",
        alt=("A path with six numbered stops. Forty reprints: a pile of sheets. Three papers: three sheets. "
             "Too good: bars close to a dashed line. The answers: a pair of scales. The small chromosome: a "
             "long and a short rod. The room of flies: a bottle."))
def chapter_map(c):
    c.view(0, 15.87, 0, 7.5)
    c.path([(0.4, 3.75), (15.5, 3.75)], color="muted", width=1.2, arrow="->")
    for k, (icon, title) in enumerate(STOPS):
        x = 1.6 + 2.5 * k
        up = k % 2 == 0
        c.circle((x, 3.75), 0.34, color="ink", width=1.1, fill="white")
        c.text((x, 3.75), str(k + 1), pos="center", size="footnotesize", color="ink")
        icon(c, x, 5.15 if up else 2.35)
        words(c, x, 6.55 if up else 0.85, title, 0.5)
