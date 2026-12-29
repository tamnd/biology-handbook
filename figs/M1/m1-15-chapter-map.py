"""M1, Chapter 15, fig:m1-15-chapter-map. The six stops of the chapter in one row."""

from _m1_15 import ENZ, PRO, chapter_map, inch, phosphate
from bhb.figlib import MARK, figure, tint


def back(p, col):
    for x in (-0.18, 0.0, 0.18):
        p.circle((x, -0.06), 0.05, fill=tint("series1", 0.3), color="ink", width=0.6)
    p.spline([(0.18, 0.02), (0.13, 0.14), (0.0, 0.18), (-0.13, 0.14), (-0.17, 0.05)], color="ink", width=0.9)
    p.path([(-0.23, 0.03), (-0.12, 0.03)], color="ink", width=1.1)


def second(p, col):
    pts = [(-0.24, 0.02), (-0.18, 0.17), (-0.07, 0.19), (-0.05, 0.08), (0.05, 0.08), (0.07, 0.19), (0.18, 0.17),
           (0.24, 0.04), (0.19, -0.10), (0.10, -0.12), (0.07, -0.03), (-0.03, -0.04), (-0.05, -0.17), (-0.17, -0.14)]
    p.spline(pts, closed=True, color=ENZ, width=0.9, fill=tint(ENZ, 0.6))


def two(p, col):
    for x, d in ((-0.13, 0.0), (0.13, 0.05)):
        for s in (-1, 1):
            y = s * (0.075 + d)
            p.rounded_rect(x - 0.09, y - 0.065, x + 0.09, y + 0.065, 0.03, fill=tint(ENZ, 0.6), color=ENZ, width=0.9)


def phos(p, col):
    p.spline([(-0.22, -0.05), (-0.12, 0.11), (0.08, 0.10), (0.18, -0.04), (0.08, -0.17), (-0.13, -0.17)], closed=True,
             color=ENZ, width=0.9, fill=tint(ENZ, 0.6))
    phosphate(p, (0.10, 0.12), 0.08)


def cut(p, col):
    for x, y, c in ((-0.23, -0.03, PRO), (-0.13, 0.03, PRO), (0.05, -0.03, ENZ), (0.14, 0.03, ENZ), (0.23, -0.03, ENZ)):
        p.circle((x, y), 0.05, fill=tint(c, 0.4), color="ink", width=0.6)
    p.path([(-0.045, -0.14), (-0.045, 0.14)], color="ink", width=1.0, dash="dashed")


def cup(p, col):
    p.path([(-0.135, -0.18), (0.135, -0.18), (0.165, 0.05), (-0.165, 0.05)], closed=True, color="series2", width=0.4,
           fill=tint("series2", 0.6))
    p.path([(-0.19, 0.18), (-0.135, -0.18), (0.135, -0.18), (0.19, 0.18)], color="ink", width=1.1)
    for x, y in ((-0.05, -0.09), (0.06, -0.03)):
        p.path([(x - 0.03, y - 0.03), (x + 0.03, y - 0.03), (x + 0.03, y + 0.03), (x - 0.03, y + 0.03)], closed=True,
               color="ink", width=0.5, fill="white", layer=MARK)


@figure("m1-15-chapter-map", size=(5.29, 1.4),
        alt="A row of six round pictures joined by arrows. The end slows the start: a row of three dots with a line"
            " that bends back from the last to the first. A second place: a plum shape with two notches. Two shapes: a"
            " tight and a stretched pair of blocks. A phosphate: a plum shape with a round marked P. One cut: a chain"
            " with a gap. Your kitchen: a cup with jelly.")
def draw(c):
    inch(c)
    chapter_map(c, [("the end|slows|the start", back), ("a second|place", second), ("two|shapes", two),
                    ("a|phosphate", phos), ("one|cut", cut), ("your|kitchen", cup)], width=5.2)
