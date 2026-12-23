"""F1, Chapter 2, fig:page-stack. Measuring one sheet of paper by measuring the whole block of pages and dividing by
the count of sheets.
"""

from _f1_02 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f1-02-page-stack", size=(w(0.8), 2.8), aspect="auto",
        alt="A closed book seen edge on, its block of pages drawn as many thin lines, with a ruler marked in"
            " millimetres held against the edge and reading about 25. A brace spans the block and is labelled the"
            " height of the stack. One thin sheet is pulled out at the top, with the rule that one sheet equals the"
            " stack height divided by the number of sheets.")
def page_stack(c):
    # the block of pages, seen edge on
    c.rounded_rect(0.0, 0.0, 3.0, 2.4, r=0.05, color="ink", fill="light")
    for i in range(1, 24):
        y = i * 0.1
        c.segment((0.08, y), (2.92, y), color="muted", width=0.3)
    # the ruler against the right edge
    c.rounded_rect(3.25, 0.0, 3.75, 2.4, r=0.03, color="ink", fill="white")
    for i in range(0, 25):
        y = i * 0.1
        major = (i % 5 == 0)
        c.segment((3.25, y), (3.25 + (0.22 if major else 0.13), y), color="ink", width=0.4)
    c.text((3.9, 2.4), "mm", pos="right", size="footnotesize", color="muted")
    c.text((3.9, 0.0), "$25$", pos="right", size="footnotesize", color="muted")
    # the brace for the stack height
    c.brace((-0.2, 0.0), (-0.2, 2.4), "", color="accent")
    c.text((-0.45, 1.2), "height of", pos="left", size="footnotesize", color="accent")
    c.text((-0.45, 0.85), "the stack", pos="left", size="footnotesize", color="accent")
    # one sheet pulled out at the top
    c.rounded_rect(0.4, 2.65, 2.6, 2.75, r=0.02, color="ink", fill="white")
    c.arrow((1.5, 2.6), (1.5, 2.45), color="muted", width=0.6)
    c.text((1.5, 3.15), "one sheet $=$", pos="center", size="footnotesize")
    c.text((1.5, 2.9), "stack height $\\div$ sheets", pos="center", size="footnotesize", color="muted")
