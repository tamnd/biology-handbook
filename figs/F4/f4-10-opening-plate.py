"""F4, Chapter 10, fig:opening-plate. The p value is the shaded sliver in the tail of the null distribution: if the

treatment did nothing, the share of shuffles that reach at least as far out as the gap you saw. The four notes
with a cross are the four things it does not say.
"""

from _f4_10 import CODE, GAP, null_hist, tick_cross, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A single mound-shaped curve rising in the middle and falling to both sides, drawn over a horizontal line"
       " of differences that reads no gap at the centre and runs to a larger gap at the right. The curve is the"
       " set of differences you would see if the treatment did nothing, the result of shuffling the labels many"
       " times as in the shuffle of the chapter before. A tall vertical line stands far out in the right tail,"
       " headed the gap you saw. The small area of the curve beyond that line, out in the tail, is shaded and"
       " labelled the p value, and the matching area in the left tail is shaded too. A banner across the top asks"
       " if the treatment did nothing, how often would chance on its own give a gap this far out. Four small notes"
       " along the bottom, each with a cross, read it is not the chance the treatment did nothing, not the chance"
       " the result was luck, not how big the effect is, and not a yes or a no on its own.")

W, H = w(1.0), 3.22
YB = 1.36

NOTES = [
    "the chance the treatment did nothing",
    "the chance the result was luck",
    "how big the effect is",
    "a yes or a no on its own",
]


@figure("f4-10-opening-plate", size=(W, H), alt=ALT)
def opening_plate(c):
    c.view(0, W, 0, H)
    c.text((W / 2, H - 0.12), "if the treatment did nothing,", size="footnotesize")
    c.text((W / 2, H - 0.29), "how often would chance give a gap this far out?", size="footnotesize")

    xof = null_hist(c, 0.65, YB, 0.16, 1.1)
    c.text((xof(0), YB - 0.13), "no gap", size="footnotesize", color="mutedtext")
    c.text((xof(12), YB - 0.13), "a larger gap", size="footnotesize", color="mutedtext")

    c.segment((xof(GAP), YB), (xof(GAP), YB + 1.18), color="ink", width=1.3)
    c.text((xof(GAP), YB + 1.3), "the gap you saw", size="footnotesize")
    c.text((xof(10.6), YB + 0.62), "the p value", pos="right", size="footnotesize", color="accent", gap=0)
    c.path([(xof(10.9), YB + 0.52), (xof(9.1), YB + 0.13)], color="accent", width=1.0, arrow="->")

    c.text((1.3, 0.86), "it is not", pos="right", size="footnotesize", gap=0)
    for k, note in enumerate(NOTES):
        y = 0.66 - 0.18 * k
        tick_cross(c, 1.36, y, s=0.045)
        c.text((1.5, y), note, pos="right", size="footnotesize", color="mutedtext", gap=0)
