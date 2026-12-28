"""F2, Chapter 11, fig:chapter-map. The six stops of the chapter."""

from _f2_11 import CODE, DYE, PALE, level, w
from _f2_kit import chapter_map as stops_map
from bhb.figlib import figure, tint


def drop(c, color):
    c.polygon([(-0.66, 0.45), (-0.55, -0.7), (0.55, -0.7), (0.66, 0.45)], fill=tint("water", 0.75), color=None)
    c.spline([(-0.35, 0.0), (-0.1, 0.25), (0.25, 0.2), (0.38, -0.1), (0.1, -0.35), (-0.2, -0.3)], closed=True, fill=PALE, color=None)
    c.circle((0, 0.08), 0.14, fill=DYE, color=None)
    c.path([(-0.72, 0.8), (-0.55, -0.7), (0.55, -0.7), (0.72, 0.8)], width=1.0)


def count(c, color):
    c.polygon([(-0.9, -0.55), (0.9, -0.55), (0.9, 0.55), (-0.9, 0.55)], fill=tint("water", 0.85), width=1.0)
    c.path([(0, -0.55), (0, 0.55)], color="muted", width=0.8, dash="dashed")
    for p in ((-0.6, 0.25), (-0.3, -0.25), (0.35, 0.2), (0.62, -0.28)):
        c.circle(p, 0.1, fill="ink", color=None)


def total(c, color):
    for i, high in enumerate((0.45, 0.8, 1.15)):
        c.polygon([(-0.8 + 0.42 * i, -0.65), (-0.48 + 0.42 * i, -0.65), (-0.48 + 0.42 * i, high - 0.65), (-0.8 + 0.42 * i, high - 0.65)],
                  fill=tint("ink", 0.7), width=0.8)
    c.arrow((0.65, -0.65), (0.65, 0.7), color="accent", width=1.4)


def weigh(c, color):
    c.path([(-0.3, -0.75), (0.3, -0.75)], width=1.4)
    c.segment((0, -0.75), (0, 0.55), width=1.1)
    c.segment((-0.65, 0.7), (0.65, 0.4), width=1.1)
    for x, y, words in ((-0.65, 0.7, "H"), (0.65, 0.4, "T S")):
        c.path([(x - 0.3, y - 0.65), (x, y), (x + 0.3, y - 0.65)], color="muted", width=0.7)
        c.arc((x, y - 0.65), 0.3, 180, 360, width=1.0)


def pay(c, color):
    c.arrow((-0.45, -0.45), (-0.45, 0.35), width=1.4)
    c.arrow((0.35, 0.75), (0.35, -0.8), color="accent", width=1.6)
    c.path([(-0.45, 0.45), (-0.45, 0.85), (0.35, 0.85)], color="muted", width=0.8, dash="dashed")


def ladder(c, color):
    for x in (-0.35, 0.35):
        c.segment((x, -0.85), (x, 0.85), color=color, width=1.1)
    for y in (-0.6, -0.2, 0.2, 0.6):
        c.segment((-0.35, y), (0.35, y), color=color, width=1.1)


@figure("f2-11-chapter-map", size=(w(1), 1.6),
        alt="A path with six stops, left to right. By themselves, a drop spreading in a glass. Counting"
            " arrangements, a box split in two with dots in both halves. The second law, an upward arrow marked"
            " total disorder only grows. Free energy, a balance weighing enthalpy against temperature times entropy."
            " Paying for a step, one downward arrow pulling a smaller upward arrow. Across scales, a ladder of free"
            " energy. The free energy and coupling stops are drawn a little larger.")
def chapter_map(c):
    stops_map(c, [(r"By\\themselves", drop), (r"Counting\\arrangements", count), (r"The second\\law", total), (r"Free\\energy", weigh),
                  (r"Paying for\\a step", pay), (r"Across\\scales", ladder)], r=0.34)
