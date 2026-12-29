"""M1, Chapter 13, fig:m1-13-chapter-map. The seven stops of the chapter."""

import math

from _m1_13 import ENZ, METAL, SUB, chapter_map, hen, inch
from bhb.figlib import figure, tint


def filt(p, col):
    p.path([(-0.20, 0.14), (0.20, 0.14), (0.05, -0.03), (0.05, -0.10), (-0.05, -0.10), (-0.05, -0.03)], closed=True,
           color="ink", width=0.8, fill=tint(ENZ, 0.6))
    for y in (-0.15, -0.21):
        p.point((0, y), color="ink", r=1.2)


def tools(p, col):
    p.path([(-0.16, -0.14), (-0.16, 0.08)], color="ink", width=1.4)
    p.path([(-0.22, 0.10), (-0.10, 0.10)], color="ink", width=3.0)
    p.path([(-0.05, -0.14), (-0.05, 0.15)], color="ink", width=1.2)
    p.path([(-0.08, -0.12), (-0.02, -0.12)], color="ink", width=2.6)
    p.path([(0.03, -0.14), (0.10, 0.02), (0.05, 0.14)], color="ink", width=1.1)
    p.path([(0.13, -0.14), (0.06, 0.02), (0.11, 0.14)], color="ink", width=1.1)
    p.path([(0.17, -0.14), (0.22, -0.14), (0.22, 0.14), (0.17, 0.09)], closed=True, color="ink", width=0.7,
           fill=tint("ink", 0.7))


def metal(p, col):
    for a in (90, 210, 330):
        x, y = math.cos(math.radians(a)), math.sin(math.radians(a))
        p.path([(0.27 * x, 0.27 * y), (0.13 * x, 0.13 * y)], color=ENZ, width=2.6)
    p.circle((0, 0), 0.115, fill=METAL, color="ink", width=0.8)
    p.label((0, 0), r"2{+}", pos="center", size="footnotesize")


def ring(p, col):
    p.arc((0, 0), 0.17, 160, 20, color="ink", width=1.3, arrow="->")
    p.arc((0, 0), 0.17, 340, 200, color="ink", width=1.3, arrow="->")


def five(p, col):
    q = [(0.17 * math.cos(math.radians(a)), 0.17 * math.sin(math.radians(a))) for a in (0, 72, 144, 216, 288)]
    p.path(q, closed=True, color="ink", width=1.2)
    for k, w in ((1, "N"), (4, "S")):
        p.circle(q[k], 0.066, fill="white", color=None)
        p.label(q[k], rf"\mathrm{{{w}}}", pos="center", size="footnotesize")


def bird(p, col):
    hen(p, (0.0, -0.21), 0.36)


def bars(p, col):
    for x, h in ((-0.14, 0.30), (0.0, 0.19), (0.14, 0.09)):
        p.path([(x - 0.05, -0.15), (x + 0.05, -0.15), (x + 0.05, h - 0.15), (x - 0.05, h - 0.15)], closed=True, color=SUB,
               fill=tint(SUB, 0.4), width=0.7)


@figure("m1-13-chapter-map", size=(5.29, 1.3),
        alt="A row of seven round pictures joined by arrows. A filter with drops below it; four small tools; a grey"
            " metal ion held by three arms; a ring of two arrows; a five-sided ring with a sulfur and a nitrogen; a"
            " hen; three bars of different height.")
def draw(c):
    inch(c)
    chapter_map(c, [("yeast|juice", filt), ("four|jobs", tools), ("zinc", metal), ("NAD", ring), ("thiamine", five),
                    ("hens", bird), ("a count", bars)], width=5.2, last="ink")
