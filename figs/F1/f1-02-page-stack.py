"""F1, Chapter 2, fig:page-stack. Measuring one sheet of paper by measuring the whole block of pages and dividing by
the count of sheets.
"""

from _f1_02 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f1-02-page-stack", size=(w(0.8), 2.4), aspect="equal",
        alt="The block of pages of a closed book lying flat, drawn as many thin lines, with a ruler marked in"
            " millimetres held upright against its edge. The ruler runs from 0 at the foot of the block to 25"
            " millimetres at its top. A brace spans the block and is labelled the height of the stack. An arrow"
            " points up from the block to one thin sheet lifted off the top, with the rule that one sheet equals"
            " the stack height divided by the number of sheets.")
def page_stack(c):
    # the unit of the canvas is one inch; 25 mm of the stack are 1.5 of them
    high, wide = 1.5, 1.9
    c.rounded_rect(0.0, 0.0, wide, high, r=0.03, fill="light")
    for i in range(1, 25):
        c.segment((0.04, i * high / 25), (wide - 0.04, i * high / 25), color="muted", width=0.3)
    # the ruler against the edge, with the zero at the foot of the block
    x = wide + 0.08
    c.rounded_rect(x, -0.06, x + 0.3, high + 0.16, r=0.02, fill="white")
    for i in range(26):
        c.segment((x, i * high / 25), (x + (0.17 if i % 5 == 0 else 0.09), i * high / 25), width=0.4)
    c.text((x + 0.33, 0.0), "0", pos="right", size="footnotesize", color="mutedtext")
    c.text((x + 0.33, high), "25 mm", pos="right", size="footnotesize", color="mutedtext")
    # the brace for the stack height
    c.brace((-0.06, 0.0), (-0.06, high), "", color="accent")
    c.text((-0.2, high / 2 + 0.085), "\\strut height of", pos="left", size="footnotesize", color="accent")
    c.text((-0.2, high / 2 - 0.085), "\\strut the stack", pos="left", size="footnotesize", color="accent")
    # one sheet lifted off the top
    c.rounded_rect(0.2, high + 0.22, wide - 0.2, high + 0.25, r=0.01, fill="white", width=0.8)
    c.arrow((wide / 2, high + 0.03), (wide / 2, high + 0.2), color="muted", width=0.7)
    c.text((wide / 2, high + 0.55), "\\strut one sheet $=$", size="footnotesize")
    c.text((wide / 2, high + 0.38), "\\strut stack height $\\div$ sheets", size="footnotesize", color="mutedtext")
