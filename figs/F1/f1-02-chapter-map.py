"""F1, Chapter 2, fig:chapter-map. The path of the chapter: news, unit, powers of ten, real digits, a range, and
measure and report.
"""

from _f1_02 import CODE, w  # noqa: F401
from bhb.figlib import figure


def _newspaper(c, x, y):
    c.rounded_rect(x - 0.45, y - 0.35, x + 0.45, y + 0.35, r=0.05, color="ink")
    for dy in (0.15, 0.0, -0.15):
        c.segment((x - 0.3, y + dy), (x + 0.3, y + dy), color="muted", width=0.5)


def _tag(c, x, y):
    c.rounded_rect(x - 0.45, y - 0.2, x + 0.45, y + 0.2, r=0.04, color="ink")
    for i in range(1, 6):
        tx = x - 0.45 + i * 0.15
        c.segment((tx, y + 0.2), (tx, y + 0.08), color="muted", width=0.5)


def _ladder(c, x, y):
    c.segment((x - 0.2, y - 0.4), (x - 0.2, y + 0.4), color="ink", width=0.9)
    c.segment((x + 0.2, y - 0.4), (x + 0.2, y + 0.4), color="ink", width=0.9)
    for dy in (-0.25, 0.0, 0.25):
        c.segment((x - 0.2, y + dy), (x + 0.2, y + dy), color="muted", width=0.6)


def _digits(c, x, y):
    c.text((x, y), "$3.0?$", pos="center", size="large", color="ink")


def _bracket(c, x, y):
    c.polyline([(x - 0.15, y + 0.35), (x - 0.35, y + 0.35), (x - 0.35, y - 0.35), (x - 0.15, y - 0.35)], color="ink")
    c.polyline([(x + 0.15, y + 0.35), (x + 0.35, y + 0.35), (x + 0.35, y - 0.35), (x + 0.15, y - 0.35)], color="ink")
    c.point((x, y), color="accent", r=2.4)


def _stack(c, x, y):
    for i, dy in enumerate((-0.2, 0.0, 0.2)):
        c.rounded_rect(x - 0.4, y + dy - 0.06, x + 0.4, y + dy + 0.06, r=0.02, color="ink")


@figure("f1-02-chapter-map", size=(w(0.9), 3.2), aspect="auto",
        alt="A map of the chapter as six stops joined by a path. The stops are: the number in the news, a number needs"
            " a unit, the powers of ten, how many digits are real, a range not a point, and measure and report. Each"
            " stop has a small picture and a number.")
def chapter_map(c):
    stops = [
        (0.0, 2.0, _newspaper, "1", "The number\nin the news"),
        (3.5, 2.0, _tag, "2", "A number\nneeds a unit"),
        (7.0, 2.0, _ladder, "3", "The powers\nof ten"),
        (7.0, 0.0, _digits, "4", "How many\ndigits are real"),
        (3.5, 0.0, _bracket, "5", "A range,\nnot a point"),
        (0.0, 0.0, _stack, "6", "Measure\nand report"),
    ]
    # the path through the stops
    c.spline([(0.0, 2.0), (3.5, 2.0), (7.0, 2.0), (7.0, 0.0), (3.5, 0.0), (0.0, 0.0)],
             color="muted", width=1.0, dash="dashed")
    for x, y, icon, num, name in stops:
        icon(c, x, y)
        c.text((x, y - 0.55), num + ". " + name.replace("\n", " "), pos="below", size="footnotesize")
