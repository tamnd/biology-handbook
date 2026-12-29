"""F9, Chapter 9: a family chart of the kind that Goddard printed in 1912, layout redrawn in short form, with letters in
place of names and with its errors marked [@goddard1912; @smithwehmeyer2012]. Full lines: the chart of 1912. Dashed
lines: what two genealogists found in the records in 2001.
"""

from _f9_09 import CODE, w, words  # noqa: F401
from bhb.figlib import figure

R = 0.27


def man(c, x, y, letter, color="ink", fill="white"):
    c.polygon([(x - R, y - R), (x + R, y - R), (x + R, y + R), (x - R, y + R)], color=color, width=1.0, fill=fill)
    c.text((x, y), "\\strut " + letter, pos="center", size="footnotesize", color=color, math=False)


def woman(c, x, y, letter, color="ink", fill="white"):
    c.circle((x, y), R + 0.02, color=color, width=1.0, fill=fill)
    c.text((x, y), "\\strut " + letter, pos="center", size="footnotesize", color=color, math=False)


def mark(c, x, y, n):
    c.circle((x, y), 0.2, color="accent", width=0.9, fill="accent")
    c.text((x, y), "\\strut " + str(n), pos="center", size="footnotesize", color="white", math=False)


@figure("f9-09-family-chart", size=(w(1), 3.5), aspect="equal",
        alt="A short family chart with letters for names. Man A stands at the top between woman B, joined to him by a "
            "full line, and woman C, his wife. From A and B a line goes down to man D, then to five people drawn with "
            "question marks, then to woman P and her daughter Q. From A and C a line goes down to a box, 496 "
            "people, all called normal. Dashed lines lead from D up to another couple, E and F. Four numbers mark "
            "errors: 1, D had other parents; 2, the worker never met many of the people; 3, a word of a "
            "neighbour became a diagnosis; 4, poverty passed down like a trait.")
def chart(c):
    # the top row
    woman(c, 2.2, 5.6, "B")
    man(c, 3.6, 5.6, "A")
    woman(c, 5.0, 5.6, "C")
    c.segment((2.2 + R, 5.6), (3.6 - R, 5.6), color="ink", width=1.0)
    c.segment((3.6 + R, 5.6), (5.0 - R, 5.6), color="ink", width=1.0)
    # the other couple, found in 2001
    man(c, 0.0, 5.6, "E", color="accent")
    woman(c, 1.0, 5.6, "F", color="accent")
    c.segment((R, 5.6), (1.0 - R, 5.6), color="accent", width=1.0, dash="dashed")
    c.path([(0.5, 5.6), (0.5, 4.75), (1.75, 4.75)], color="accent", width=1.0, dash="dashed")
    c.segment((1.75, 4.75), (2.0, 4.45), color="accent", width=1.0, dash="dashed")
    # D and the people below him
    c.path([(2.9, 5.6), (2.9, 4.9), (2.2, 4.9), (2.2, 4.2 + R)], color="ink", width=1.0)
    man(c, 2.2, 4.2, "D")
    c.segment((2.2, 4.2 - R), (2.2, 3.4), color="ink", width=1.0)
    xs = (0.4, 1.3, 2.2, 3.1, 4.0)
    c.segment((xs[0], 3.4), (xs[-1], 3.4), color="ink", width=1.0)
    for i, x in enumerate(xs):
        c.segment((x, 3.4), (x, 2.8 + R), color="ink", width=1.0)
        (man if i % 2 else woman)(c, x, 2.8, "?", color="muted")
    c.segment((2.2, 2.8 - R), (2.2, 1.7 + R), color="ink", width=1.0)
    woman(c, 2.2, 1.7, "P")
    c.segment((2.2, 1.7 - R), (2.2, 0.6 + R), color="ink", width=1.0)
    woman(c, 2.2, 0.6, "Q")
    # the other line
    c.path([(4.3, 5.6), (4.3, 4.5)], color="ink", width=1.0)
    c.rounded_rect(3.35, 3.75, 5.3, 4.5, 0.1, color="muted", fill="white", width=1.0)
    words(c, 4.32, 4.12, ("496 people,", "all \u201cnormal\u201d"), step=0.33)
    # the marks and the list
    mark(c, 1.5, 4.25, 1)
    mark(c, 4.55, 2.8, 2)
    mark(c, 2.8, 1.7, 3)
    mark(c, 1.55, 1.15, 4)
    rows = [(1, ("D had other", "parents, E and F")), (2, ("the worker never", "met many of them")),
            (3, ("a word of a neighbour", "became a diagnosis")), (4, ("poverty passed down", "like a trait"))]
    for k, (n, lines) in enumerate(rows):
        y = 5.3 - 1.45 * k
        mark(c, 6.4, y, n)
        words(c, 6.8, y, lines, pos="right")
