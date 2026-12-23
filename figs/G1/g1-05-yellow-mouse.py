"""G1, Chapter 5, fig:yellow-mouse. Two yellow mice crossed, drawn as a Punnett square. Each yellow mouse is A-Y a,

so the square gives one A-Y A-Y to two A-Y a to one a a. The A-Y A-Y cell dies before birth, so among the mice that
are born the ratio is two yellow to one dark, not three to one [@cuenot1905; @castle1910].
"""

from _g1_05 import CODE, mouse, punnett, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import tint

YELLOW = tint("accent", 0.45)
DARK = tint("ink", 0.5)


@figure("g1-05-yellow-mouse", size=(w(0.64), 3.25), aspect="equal",
        alt="A Punnett square for a cross of two yellow mice, each A-Y a. Across the top and down the side are the"
            " gametes A-Y and a. The four cells hold: top left A-Y A-Y, drawn as a pale mouse crossed out with the"
            " word dies; top right and bottom left A-Y a, a yellow mouse; bottom right a a, a dark mouse. A line"
            " below reads two yellow to one dark, because the A-Y A-Y dies.")
def yellow_mouse(c):
    mouse(c, 3.6, 7.1, s=0.3, fill=YELLOW)
    c.text((4.7, 7.0), "x", pos="center", size="footnotesize", color="mutedtext")
    mouse(c, 5.6, 7.1, s=0.3, fill=YELLOW)

    def body(c, cx, cy, i, j):
        a, b = ("Y" if i == 0 else ""), ("Y" if j == 0 else "")
        if i == 0 and j == 0:  # A^Y A^Y: dies
            mouse(c, cx, cy + 0.22, s=0.32, fill="light", outline="muted")
            c.segment((cx - 0.5, cy + 0.6), (cx + 0.5, cy - 0.15), color="accent", width=1.2)
            c.segment((cx - 0.5, cy - 0.15), (cx + 0.5, cy + 0.6), color="accent", width=1.2)
            c.text((cx, cy - 0.5), r"A^{Y}A^{Y}\ \mathrm{dies}", pos="center", size="footnotesize",
                   math=True, color="mutedtext")
        else:
            fill = YELLOW if (i == 0 or j == 0) else DARK
            mouse(c, cx, cy + 0.22, s=0.32, fill=fill)
            g = (r"A^{Y}" if i == 0 else "a") + (r"A^{Y}" if j == 0 else "a")
            c.text((cx, cy - 0.5), g, pos="center", size="footnotesize", math=True, color="mutedtext")

    punnett(c, x0=2.9, y0=1.4, cell=2.2, top=[r"A^{Y}", "a"], side=[r"A^{Y}", "a"], body=body)
    c.text((4.7, 0.65), "2 yellow : 1 dark", pos="center", size="footnotesize", color="ink")
