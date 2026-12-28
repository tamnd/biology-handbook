"""F1, Chapter 1, fig:onion-scale. How to read a real size off a picture. A strip of onion skin cells sits above a
printed scale, both photographed at the same zoom. One cell spans about a third of a millimetre on the scale, so you
can place it on the ladder of sizes without a microscope that measures for you.
"""

from _f1_01 import CODE, w  # noqa: F401
from bhb.figlib import figure

X0, X1 = 8, 92                 # the left and right of the field and the scale
MM = (X1 - X0) / 4.0           # one millimetre on the printed scale, in canvas units


@figure("f1-01-onion-scale", size=(w(0.85), 1.5), aspect="auto",
        alt="Two strips, one above the other, lined up at the same width. The top strip is a row of long brick-"
            " shaped onion skin cells, each with a small dot for its nucleus. The bottom strip is a printed"
            " ruler marked 0, 1, 2, 3 and 4 millimetres. A bracket over one onion cell lines up with the ruler"
            " and shows the cell is about 0.3 millimetre long.")
def onion_scale(c):
    ytop, ybot = 47, 39        # the onion strip
    cell = 0.33 * MM
    for k in range(12):        # a row of long onion cells, like bricks laid end to end
        x = X0 + k * cell
        c.rounded_rect(x, ybot, x + cell, ytop, 1.0, color="ink", width=0.9, fill="white")
        c.point((x + 0.55 * cell, (ytop + ybot) / 2), color="muted", r=1.3)

    # the printed scale
    ysc = 24
    c.segment((X0, ysc), (X1, ysc), color="ink", width=1.2)
    for k in range(5):
        xk = X0 + k * MM
        c.tick((xk, ysc), (0, -1), length=5.0)
        c.text((xk, ysc - 3.4), str(k), pos="below", size="footnotesize")
        if k < 4:
            for j in range(1, 10):
                c.tick((xk + j * MM / 10, ysc), (0, -1), length=2.4)
    c.text((X1 + 1.5, ysc), "mm", pos="right", size="footnotesize", color="mutedtext")

    # mark one cell against the scale
    c.brace((X0, 48.5), (X0 + cell, 48.5), "about 0.3 mm", math=False)
    for x in (X0, X0 + cell):
        c.segment((x, ybot), (x, ysc), color="accent", width=0.8, dash="dashed")
