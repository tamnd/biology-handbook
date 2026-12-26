"""F4, Chapter 10, fig:opening-plate. The p value is the shaded sliver in the tail of the null distribution: if the

treatment did nothing, the share of shuffles that reach at least as far out as the gap you saw. The four crossed-out
notes are the four things it does not say.
"""

from _f4_10 import CODE, null_hist, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A single mound-shaped curve rising in the middle and falling to both sides, drawn over a horizontal line of"
       " differences that reads no gap at the centre and runs to a larger gap at the right. The curve is the set of"
       " differences you would see if the treatment did nothing, the result of shuffling the labels many times as in"
       " the shuffle of the chapter before. A tall vertical line stands far out in the right tail, headed the gap you"
       " saw. The small area of the curve beyond that line, out in the tail, is shaded and labelled the p value. A"
       " banner across the top asks if the treatment did nothing, how often would chance on its own give a gap this"
       " far out. Four small crossed-out notes along the bottom read it is not the chance the treatment did nothing,"
       " not the chance the result was luck, not how big the effect is, and not a yes or a no on its own.")

N, VMIN, VMAX, BINW, PEAK = 25, -12, 12, 0.30, 2.5
YB, GAP, X0 = 2.2, 8.0, 0.8

NOTES = [
    "not the chance the treatment did nothing",
    "not the chance the result was luck",
    "not how big the effect is",
    "not a yes or a no on its own",
]


@figure("f4-10-opening-plate", size=(w(1.0), 3.6), aspect="auto", alt=ALT)
def opening_plate(c):
    midx = X0 + N * BINW / 2
    c.text((midx, YB + PEAK + 0.9), "if the treatment did nothing,", pos="center", size="footnotesize")
    c.text((midx, YB + PEAK + 0.5), "how often would chance give a gap this far out?", pos="center",
           size="footnotesize")

    xof = null_hist(c, X0, YB, N, BINW, PEAK, VMIN, VMAX, GAP)
    for v in (VMIN, 0, GAP, VMAX):
        c.text((xof(v), YB - 0.1), str(int(v)), pos="below", size="scriptsize", color="mutedtext")

    c.segment((xof(GAP), YB), (xof(GAP), YB + PEAK + 0.15), color="ink", width=1.3)
    c.text((xof(GAP), YB + PEAK + 0.2), "the gap you saw", pos="above", size="scriptsize")
    c.path([(xof(10.8), YB + 0.9), (xof(10.0), YB + 0.2)], color="accent", width=0.9, arrow="->")
    c.text((xof(10.8), YB + 1.0), "the p value", pos="above", size="scriptsize", color="accent")

    for k, note in enumerate(NOTES):
        y = YB - 0.85 - 0.44 * k
        c.text((midx, y), note, pos="center", size="scriptsize", color="mutedtext")
        c.segment((midx - 2.4, y + 0.05), (midx + 2.4, y + 0.05), color="accent", width=0.7)
