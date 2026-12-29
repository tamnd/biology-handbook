"""G2, Chapter 9, fig:g2-09-opening-plate. All 1,608 letters of the beta-globin gene as bars, and the one that changes."""

from itertools import groupby

from _g2_09 import BASE, CODE, EXONS, FIVE, RNA, THREE, gene, inch, letters  # noqa: F401
from bhb.figlib import figure

ROWS, LONG = 8, 201
X0, W = 0.2, 4.86 / 201
H, GAP = 0.15, 0.1


@figure(
    "g2-09-opening-plate",
    size=(5.29, 3.45),
    alt=(
        "Above, fifteen letters of the beta-globin gene from the 5' to the 3' side: ACT CCT GAG GAG AAG. The A of the first GAG has a thick frame, and an arrow leads "
        "from it to a T. Below, eight rows of thin bars in four colours show all 1,608 letters of the gene. An orange line under the bars marks the "
        "three exons. Two thin lines lead from the fifteen letters to their place in the first row."
    ))
def opening_plate(c):
    inch(c)
    at = gene()
    s = at(1, 1608)
    top = 2.05
    for k in range(ROWS):
        y, i = top - k * (H + GAP), k * LONG
        for b, run in groupby(range(i, i + LONG), key=lambda j: s[j]):
            run = list(run)
            u, v = X0 + (run[0] - i) * W, X0 + (run[-1] + 1 - i) * W
            c.path([(u, y), (v, y), (v, y + H), (u, y + H)], closed=True, fill=BASE[b], color=None)
        for a, b in EXONS:
            u, v = max(a - 1, i), min(b, i + LONG)
            if u < v:
                c.path([(X0 + (u - i) * W, y - 0.03), (X0 + (v - i) * W, y - 0.03)], color=RNA, width=2.0)
    c.text((X0, top + H / 2), FIVE, pos="left", gap=2)
    c.text((X0 + LONG * W, top - 7 * (H + GAP) + H / 2), THREE, pos="right", gap=2)
    # the window: places 63 to 77
    step, y = 0.24, 2.72
    x = X0 + 69.5 * W - 7 * step
    x = max(x, 0.42)
    letters(c, x, y, at(63, 15), step=step, long=0.2)
    c.text((x - step / 2, y + 0.1), FIVE, pos="left", gap=2)
    c.text((x + 14.5 * step, y + 0.1), THREE, pos="right", gap=2)
    m = x + 7 * step
    c.rounded_rect(m - 0.13, y - 0.02, m + 0.13, y + 0.265, 0.02, color="ink", width=2.0)
    c.arrow((m, y + 0.29), (m, y + 0.46), color="ink", width=1.2)
    letters(c, m, y + 0.48, "T", step=step, long=0.2)
    u, v = X0 + 62 * W, X0 + 77 * W
    for p, q in (((x - step / 2, y - 0.03), (u, top + H + 0.01)), ((x + 14.5 * step, y - 0.03), (v, top + H + 0.01))):
        c.path([p, q], color="muted", width=0.8)
    c.path([(X0 + 69 * W, top - 0.0), (X0 + 70 * W, top), (X0 + 70 * W, top + H), (X0 + 69 * W, top + H)], closed=True, color="ink", width=1.2)
