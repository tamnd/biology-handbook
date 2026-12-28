"""F1, Chapter 16, fig:summary. The chapter in one picture: one idea, provenance, carried from the trail back to a
number's source, through the four parts a number carries and the two warning numbers, to the lesson of the volume,
that a number is worth the trail back to the measurement that made it.
"""

from _f1_16 import CODE, document, magnifier, paper_with_chart, table, w  # noqa: F401
from bhb.figlib import figure, tint


BOXES = [(0.62, "the trail", ("trace a number", "to its primary", "source")),
         (1.97, "the parts", ("method, organism,", "condition,", "range")),
         (3.32, "the warnings", ("ten to one and", "amoeba genome", "lost their source")),
         (4.67, "the lesson", ("a number is worth", "the trail back to", "the measurement"))]


@figure("f1-16-summary", size=(w(1), 1.95), aspect="equal",
        alt="Four panels in a row joined by arrows, each a step from the chapter. The first, the trail, shows a"
            " magnifying glass following an arrow from a table back to a paper and reads trace a number to its"
            " primary source. The second, the parts, shows a card with four rows and reads method, organism,"
            " condition, range. The third, the warnings, shows two faded numbers, 10 to 1 and 200 times, and"
            " reads ten to one and the amoeba genome lost their source. The fourth, the lesson, shows an arrow"
            " into a paper with a chart on it and reads a number is worth the trail back to the measurement. The"
            " picture carries one idea, provenance, from the trail back to the lesson of the volume.")
def summary(c):
    # the unit of the canvas is one inch
    for x, title, lines in BOXES:
        c.rounded_rect(x - 0.58, 0.05, x + 0.58, 1.9, 0.08, color="ink", width=1.0, fill="white")
        c.text((x, 1.76), "\\strut " + title, pos="center", size="footnotesize")
        for k, line in enumerate(lines):
            c.text((x, 0.58 - 0.18 * k), "\\strut " + line, pos="center", size="footnotesize", color="mutedtext")
        if x < 4:
            c.segment((x + 0.59, 0.98), (x + 0.76, 0.98), color="ink", width=1.0, arrow="->")
    # from a table back to a paper, under a magnifying glass
    document(c, 0.28, 1.15, s=0.42, fill=tint("ink", 0.9))
    table(c, 0.96, 1.15, 0.42)
    c.segment((0.76, 1.05), (0.48, 1.05), color="ink", width=1.0, arrow="->")
    magnifier(c, 0.59, 1.42, s=0.36)
    # a card with four rows
    c.rounded_rect(1.57, 0.84, 2.37, 1.56, 0.04, color="ink", width=1.0, fill=tint("ink", 0.95))
    for k in range(4):
        c.point((1.67, 1.44 - 0.16 * k), color="ink", r=1.4)
        c.segment((1.75, 1.44 - 0.16 * k), (2.27, 1.44 - 0.16 * k), color="muted", width=0.9)
    # two numbers in faded letters
    c.text((3.32, 1.4), r"$10 : 1$", pos="center", color="mutedtext")
    c.text((3.32, 1.05), r"$\times\, 200$", pos="center", color="mutedtext")
    # back to the measurement
    paper_with_chart(c, 4.45, 1.2, 0.62)
    c.segment((5.1, 1.2), (4.78, 1.2), color="ink", width=1.6, arrow="->")
