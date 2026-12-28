"""L5, Chapter 1, fig:l5-01-map (index.md). The seven stops of the chapter, and under them the sixteen chapters of the volume."""

import _l5_01 as d
from _l5_01 import BLUE, BROWN, CODE, GREEN, RED, boxed, lines, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.2
R = 0.29


def people(c, x, y):
    d.person(c, x - 0.1, y - 0.22, 0.42, hat="wide", book=False)
    d.person(c, x + 0.1, y - 0.22, 0.42, hat="cap", top=tint(GREEN, 0.5), book=False)


def plan(c, x, y):
    boxed(c, x - 0.14, y - 0.2, x + 0.14, y + 0.2, fill=d.PAPER)
    for k in range(6):
        c.segment((x - 0.04, y + 0.15 - 0.06 * k), (x + 0.1, y + 0.15 - 0.06 * k), color="muted", width=0.8)
        c.circle((x - 0.09, y + 0.15 - 0.06 * k), 0.014, color=None, fill="accent", n=10)


def danger(c, x, y):
    d.cloud(c, x, y + 0.07, 0.38)
    d.bolt(c, x, y - 0.08, 0.26)


def leave(c, x, y):
    """A stone back in its print."""
    c.segment((x - 0.23, y - 0.08), (x + 0.23, y - 0.08), color="ink", width=0.8)
    d.Pen(c, x, y - 0.08, 0.34).blob([(-0.45, 0.02), (-0.36, 0.34), (0.0, 0.46), (0.38, 0.3), (0.46, 0.02), (0.0, -0.12)], fill=tint("ink", 0.6), width=0.8)


STOPS = [(lambda c, x, y: d.tree(c, x, y - 0.21, 0.42), ["one", "tree"]), (people, ["who", "goes out"]), (plan, ["the", "plan"]),
         (lambda c, x, y: d.clothbag(c, x, y - 0.19, 0.3), ["the", "bag"]), (danger, ["dangers"]), (leave, ["take", "and leave"]),
         (lambda c, x, y: d.clock(c, x, y, 0.18, hour=2), ["ten", "minutes"])]
PARTS = [("Seeing", BLUE, ["going out", "the notebook", "drawing", "time and place"]),
         ("Naming", GREEN, ["names", "trees", "birds", "insects", "signs", "fungi", "water life"]),
         ("Counting", BROWN, ["a fair sample", "what hides", "a question"]),
         ("Sharing", RED, ["records", "care"])]
assert len(STOPS) == 7 and sum(len(p[2]) for p in PARTS) == 16


@figure("l5-01-map", size=(W, H), aspect="equal",
        alt="At the top a path with seven stops: 1, one tree; 2, who goes out; 3, the plan; 4, the bag; 5, dangers; 6, take and leave;"
            " 7, ten minutes. Below, the sixteen chapters of the volume in four columns. Seeing: 1 going out, 2 the notebook, 3 drawing,"
            " 4 time and place. Naming: 5 names, 6 trees, 7 birds, 8 insects, 9 signs, 10 fungi, 11 water life. Counting: 12 a fair"
            " sample, 13 what hides, 14 a question. Sharing: 15 records, 16 care.")
def chapter_map(c):
    c.view(0, W, 0, H)
    y = 2.89
    for k, (draw, words) in enumerate(STOPS):
        x = 0.4 + 0.75 * k
        if k:
            c.path([(x - 0.75 + R + 0.02, y), (x - R - 0.02, y)], color="accent", width=1.1, arrow="->")
        c.circle((x, y), R, color="ink", fill="white", width=0.9, n=50)
        draw(c, x, y)
        lines(c, x, y - R - 0.13, [f"{k + 1}~~{words[0]}"] + words[1:], color="ink")
    n = 0
    top, col = 1.82, 1.305
    for j, (name, hue, chapters) in enumerate(PARTS):
        x = 0.03 + j * col
        boxed(c, x, top - 0.13, x + col - 0.08, top + 0.13, fill=tint(hue, 0.65), width=0.8)
        c.text((x + (col - 0.08) / 2, top), f"\\strut \\textbf{{{name}}}", color="ink")
        for k, one in enumerate(chapters):
            n += 1
            c.text((x + 0.02, top - 0.3 - 0.215 * k), f"\\strut {n}~~{one}", pos="right", color="ink")
