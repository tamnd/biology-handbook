"""F4, Chapter 10, fig:summary. The chapter on one picture: the p value as the tail of the null distribution, the

line alpha you draw before you look, the two mistakes at that line, and the way a rare effect fills a journal with
false alarms.
"""

from _f4_10 import CODE, null_hist, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("A single picture of the chapter. At the centre a mound-shaped null distribution with a shaded tail, labelled"
       " the p value is the tail share if the treatment does nothing. A vertical line cuts the tail, labelled the"
       " line alpha you draw before you look. To one side a small two-by-two grid marks the two mistakes, a false"
       " alarm and a missed effect. Below, a short tree splits a box of tests into true hits and false alarms,"
       " labelled a rare effect means many significant results are false. A banner across the top reads what the p"
       " value is, and is not.")

N, VMIN, VMAX, BINW, PEAK = 16, -10, 10, 0.26, 1.7
YB, GAP, X0 = 5.4, 6.5, 1.0
SZ = "scriptsize"


def mini_grid(c, cx, cy):
    s = 0.5
    for i in (0, 1):
        for j in (0, 1):
            shade = "accent" if i == j else None
            c.rounded_rect(cx + i * s, cy + j * s, cx + (i + 1) * s, cy + (j + 1) * s, 0.02,
                           color="mutedtext", width=0.8, fill=tint(shade, 0.75) if shade else None)
    c.text((cx + s, cy + 2 * s + 0.15), "two mistakes", pos="above", size=SZ)
    c.text((cx + 2 * s + 0.1, cy + 1.5 * s), "false alarm", pos="right", size=SZ, color="accent")
    c.text((cx + 2 * s + 0.1, cy + 0.5 * s), "missed effect", pos="right", size=SZ, color="accent")


def mini_tree(c, cx, cy):
    c.rounded_rect(cx - 0.5, cy + 1.0, cx + 0.5, cy + 1.4, 0.03, color="mutedtext", width=0.8)
    c.text((cx, cy + 1.2), "tests", pos="center", size=SZ, color="mutedtext")
    for dx, col, lab in ((-0.9, "ink", "hits"), (0.9, "accent", "false")):
        c.segment((cx, cy + 1.0), (cx + dx, cy + 0.5), color="muted", width=0.8)
        c.point((cx + dx, cy + 0.4), r=1.6, color=col)
        c.text((cx + dx, cy + 0.3), lab, pos="below", size=SZ, color=col)
    c.text((cx, cy - 0.2), "a rare effect:", pos="center", size=SZ)
    c.text((cx, cy - 0.55), "many are false", pos="center", size=SZ, color="accent")


@figure("f4-10-summary", size=(w(0.9), 3.4), aspect="auto", alt=ALT)
def summary(c):
    midx = X0 + N * BINW / 2
    c.text((4.6, 8.7), "what the p value is, and is not", pos="center", size="footnotesize")

    xof = null_hist(c, X0, YB, N, BINW, PEAK, VMIN, VMAX, GAP)
    c.segment((xof(GAP), YB), (xof(GAP), YB + PEAK + 0.1), color="ink", width=1.2)
    c.text((xof(GAP) + 0.1, YB + PEAK * 0.7), r"the line $\alpha$,", pos="right", size=SZ)
    c.text((xof(GAP) + 0.1, YB + PEAK * 0.7 - 0.35), "set before you look", pos="right", size=SZ, color="mutedtext")
    c.text((midx, YB - 0.4), r"the p value is the tail share if the treatment does nothing",
           pos="center", size=SZ, color="mutedtext")

    mini_grid(c, 1.2, 1.2)
    mini_tree(c, 7.4, 1.6)
