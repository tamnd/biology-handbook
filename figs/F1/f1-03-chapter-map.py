"""F1, Chapter 3, fig:chapter-map. The path of the chapter: the piano tuners, split into factors, a low and a high,
the geometric mean, the leaves on a tree, a check from a second direction, and estimates across scales.
"""

from _f1_03 import CODE, w  # noqa: F401
from bhb.figlib import figure


def _envelope(c, x, y):
    c.rounded_rect(x - 0.4, y - 0.28, x + 0.4, y + 0.28, r=0.04, color="ink")
    c.polyline([(x - 0.4, y + 0.28), (x, y), (x + 0.4, y + 0.28)], color="muted", width=0.6)
    c.circle((x + 0.18, y - 0.1), 0.12, color="ink")


def _branch_icon(c, x, y):
    c.point((x - 0.35, y), color="ink", r=2.2)
    for dy in (-0.25, 0.0, 0.25):
        c.segment((x - 0.35, y), (x + 0.35, y + dy), color="muted", width=0.6)
        c.point((x + 0.35, y + dy), color="ink", r=1.8)


def _bracket(c, x, y):
    c.segment((x - 0.35, y), (x + 0.35, y), color="muted", width=0.8)
    c.tick((x - 0.25, y), (0, 1), length=6, color="ink")
    c.tick((x + 0.25, y), (0, 1), length=6, color="ink")


def _gmean(c, x, y):
    c.segment((x - 0.35, y), (x + 0.35, y), color="ink", width=0.8)
    c.point((x, y), color="accent", r=2.6)


def _tree(c, x, y):
    c.segment((x, y - 0.3), (x, y + 0.1), color="ink", width=0.9)
    for dx in (-0.25, 0.0, 0.25):
        c.segment((x, y + 0.05), (x + dx, y + 0.3), color="muted", width=0.6)
    c.circle((x + 0.25, y + 0.3), 0.07, color="accent", fill="accent")


def _meet(c, x, y):
    c.arrow((x - 0.4, y + 0.2), (x, y), color="muted", width=0.6)
    c.arrow((x + 0.4, y + 0.2), (x, y), color="muted", width=0.6)
    c.point((x, y), color="ink", r=2.0)


def _scales(c, x, y):
    for dx, r in ((-0.3, 0.07), (-0.05, 0.13), (0.25, 0.22)):
        c.circle((x + dx, y), r, color="ink", fill="light")


@figure("f1-03-chapter-map", size=(w(0.9), 3.3), aspect="auto",
        alt="A path with seven stops, left to right then back, each with a small icon. The piano tuners: an envelope"
            " with a ringed answer. Split into factors: a number branching into a product of smaller numbers. A low"
            " and a high: a bracket on a line. The geometric mean: a point halfway between a low and a high on a scale"
            " of tens. The leaves on a tree: a tree with a twig picked out. Check from a second direction: two arrows"
            " meeting. Estimates across scales: a row of things of growing size.")
def chapter_map(c):
    stops = [
        (0.0, 2.1, _envelope, "1", "The piano\ntuners"),
        (3.5, 2.1, _branch_icon, "2", "Split into\nfactors"),
        (7.0, 2.1, _bracket, "3", "A low and\na high"),
        (10.5, 2.1, _gmean, "4", "The geometric\nmean"),
        (10.5, 0.0, _tree, "5", "The leaves\non a tree"),
        (7.0, 0.0, _meet, "6", "Check from a\nsecond direction"),
        (3.5, 0.0, _scales, "7", "Estimates\nacross scales"),
    ]
    c.spline([(0.0, 2.1), (3.5, 2.1), (7.0, 2.1), (10.5, 2.1), (10.5, 0.0), (7.0, 0.0), (3.5, 0.0)],
             color="muted", width=1.0, dash="dashed")
    for x, y, icon, num, name in stops:
        icon(c, x, y)
        c.text((x, y - 0.5), num + ". " + name.replace("\n", " "), pos="below", size="footnotesize")
