"""F1, Chapter 7, fig:chapter-map. The path of the chapter: the square and the cube, the surface-to-volume ratio,
feeding by diffusion, the ways a body wins surface back, the idea across scales, and the wrong ideas to watch for.
"""

from _f1_07 import CODE, cube, w  # noqa: F401
from bhb.figlib import figure, tint


def square_and_cube(c, x, y, s=0.2):
    c.polygon([(x - 0.26, y - 0.1), (x - 0.08, y - 0.1), (x - 0.08, y + 0.08), (x - 0.26, y + 0.08)],
              color="ink", width=0.7, fill="white")
    cube(c, (x + 0.02, y - 0.1), 0.16, faces={"front"}, width=0.5)


def ratio_falls(c, x, y, s=0.2):
    cube(c, (x - 0.24, y - 0.08), 0.16, faces={"front", "top"}, width=0.5)
    c.segment((x - 0.02, y + 0.12), (x + 0.26, y - 0.12), color="accent", width=1.0, arrow="->")


def diffusion(c, x, y, s=0.2):
    c.circle((x, y), 0.2, color="ink", width=0.8)
    c.point((x, y), color="ink", r=1.4)
    for dx, dy in [(0.2, 0), (-0.2, 0), (0, 0.2), (0, -0.2)]:
        c.arrow((x + dx, y + dy), (x + dx * 0.3, y + dy * 0.3), color="muted", width=0.5)


def fold_branch(c, x, y, s=0.2):
    c.polyline([(x - 0.28, y - 0.12), (x - 0.22, y + 0.08), (x - 0.16, y - 0.12), (x - 0.1, y + 0.08),
                (x - 0.04, y - 0.12)], color="ink", width=0.7)
    c.segment((x + 0.14, y - 0.12), (x + 0.14, y + 0.12), color="ink", width=0.7)
    c.segment((x + 0.14, y + 0.02), (x + 0.26, y + 0.12), color="ink", width=0.6)
    c.segment((x + 0.14, y + 0.02), (x + 0.02, y + 0.12), color="ink", width=0.6)


def ladder(c, x, y, s=0.18):
    c.segment((x - 0.12, y - 0.2), (x - 0.12, y + 0.2), color="ink", width=0.8)
    c.segment((x + 0.12, y - 0.2), (x + 0.12, y + 0.2), color="ink", width=0.8)
    for k in range(4):
        yy = y - 0.15 + k * 0.1
        c.segment((x - 0.12, yy), (x + 0.12, yy), color="ink", width=0.6)


def warning(c, x, y, s=0.24):
    c.spline([(x, y + s), (x + s, y - s * 0.7), (x - s, y - s * 0.7), (x, y + s)], color="ink", width=1.0,
             closed=True)
    c.text((x, y - 0.12), "!", size="footnotesize")


STOPS = [
    (1.0, square_and_cube, "1", ["The square", "and the cube"]),
    (3.0, ratio_falls, "2", ["Surface over", "volume"]),
    (5.0, diffusion, "3", ["Feeding by", "diffusion"]),
    (7.0, fold_branch, "4", ["Fold, branch", "and flatten"]),
    (9.0, ladder, "5", ["Across", "scales"]),
    (11.0, warning, "6", ["Wrong ideas", "to watch for"]),
]


@figure("f1-07-chapter-map", size=(w(0.9), 2.1), aspect="equal",
        alt="A path with six stops, left to right, each with a number and a small icon. One, the square and the cube,"
            " a flat square beside a solid cube. Two, surface over volume, a cube with its skin shaded and a falling"
            " line. Three, feeding by diffusion, a small cell with arrows reaching the centre and a large one where"
            " they fall short. Four, fold, branch and flatten, a folded sheet, a branching tree and a thin leaf. Five,"
            " across scales, a ladder from a bacterium to a whale. Six, wrong ideas to watch for, a warning triangle."
            " The first two build the tool, the third turns the ratio into a time, the fourth reads off the answers of"
            " the body, and the last two place it and clear up mistakes.")
def chapter_map(c):
    c.path([(0.4, 0), (11.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, num, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, 0.95), 0.37, color="muted", width=0.8, fill=tint("ink", 0.95))
        icon(c, x, 0.95)
        c.text((x, 0.4), num, pos="above", size="footnotesize", color="mutedtext")
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
