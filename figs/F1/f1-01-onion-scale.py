"""F1, Chapter 1, fig:onion-scale. How to read a real size off a picture. A strip of onion skin cells sits above a

printed scale, both photographed at the same zoom. One cell spans about a third of a millimetre on the scale, so you
can place it on the ladder of sizes without a microscope that measures for you.
"""

from _f1_01 import CODE, w  # noqa: F401
from bhb.figlib import figure

X0, X1 = 8, 92                 # the left and right of the field and the scale
MM = (X1 - X0) / 4.0           # one millimetre on the printed scale, in canvas units


@figure("f1-01-onion-scale", size=(w(0.85), 2.4), aspect="auto",
        alt="Two strips, one above the other, lined up at the same width. The top strip is a row of long brick-shaped"
            " onion skin cells, each with a small dot for its nucleus. The bottom strip is a printed ruler marked 0,"
            " 1, 2, 3 and 4 millimetres. A bracket over one onion cell lines up with the ruler and shows the cell is"
            " about 0.3 millimetre long. A note reads: measured on the same picture as the scale, so the length is"
            " read straight off the ruler.")
def onion_scale(c):
    ytop, ybot = 52, 40        # the onion strip
    # a row of long onion cells, like bricks laid end to end
    x = X0
    cell_w = 0.33 * MM
    while x < X1 - 1:
        wloc = min(cell_w, X1 - x)
        c.rounded_rect(x, ybot, x + wloc, ytop, 1.2, color="ink", width=0.9, fill="white")
        c.point((x + wloc * 0.55, (ytop + ybot) / 2), color="muted", r=1.1)
        x += wloc
    # a second, offset row below for the brick pattern
    ytop2, ybot2 = 39, 27
    x = X0 - 0.5 * cell_w
    while x < X1 - 1:
        xa = max(x, X0)
        wloc = min(x + cell_w, X1) - xa
        if wloc > 0.5:
            c.rounded_rect(xa, ybot2, xa + wloc, ytop2, 1.2, color="ink", width=0.9, fill="white")
        x += cell_w

    # the printed scale
    ysc = 14
    c.segment((X0, ysc), (X1, ysc), color="ink", width=1.2)
    for k in range(5):
        xk = X0 + k * MM
        c.tick((xk, ysc), (0, -1), length=2.6)
        c.text((xk, ysc - 3.4), str(k), pos="below", size="footnotesize")
        if k < 4:
            for j in range(1, 10):
                c.tick((xk + j * MM / 10, ysc), (0, -1), length=1.1)
    c.text((X1 + 0.5, ysc - 3.4), "mm", pos="right", size="footnotesize", color="mutedtext")

    # mark one cell against the scale
    c.brace((X0, 58), (X0 + 0.33 * MM, 58), "about 0.3 mm", math=False)
    c.segment((X0, ybot), (X0, ysc), color="accent", width=0.6, dash="dashed")
    c.segment((X0 + 0.33 * MM, ybot), (X0 + 0.33 * MM, ysc), color="accent", width=0.6, dash="dashed")
