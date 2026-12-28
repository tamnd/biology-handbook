"""C1, Chapter 12, fig:switching-off. The cyclic AMP relay drawn once more, with its four off-switches marked by small
scissors. 1, the signal molecule leaves the receptor. 2, the G protein cuts its own GTP and rejoins. 3, a
phosphodiesterase cuts the ring of cyclic AMP into a straight, dead form. 4, a phosphatase pulls the phosphate tags off
the target proteins. Every on-switch has a matching off-switch, so the signal can end. A drawing of our own, not to
scale."""

from _c1_kit import inches, lines
from bhb.figlib import figure
from bhb.figlib import tint
from _c1_12 import (ENERGY, ENZYME, GPROTEIN, MESSENGER, SIGNAL, alpha, dot, enzyme, nucleotide, partner, patch, ring, scissors,
    seven, tag, target, whole, wide7)


CODE = "C1"


@figure("c1-12-switching-off", size=(4.8, 2.35),
        alt="The cyclic AMP relay drawn once more, with four off-switches side by side; scissors mark the three"
            " that cut. First, the signal molecule leaves the receptor. Second, the G protein cuts its own GTP and"
            " switches off, rejoining into one piece. Third, an enzyme called a phosphodiesterase cuts the ring of"
            " cyclic AMP into a straight, dead form. Fourth, a phosphatase pulls the phosphate tags off the target"
            " proteins.")
def switching_off(c):
    inches(c, 4.8, 2.35)
    wide, y0, y1, y = 1.1, 0.42, 2.0, 1.4
    x = [0.02 + 1.18 * k for k in range(4)]
    mid = [a + wide / 2 for a in x]
    words = (r"the signal\\leaves", r"the timer\\cuts GTP", "phosphodiesterase", "phosphatase")
    for k in range(4):
        patch(c, x[k], x[k] + wide, y0, y1, y, [(mid[0] - wide7(), mid[0] + wide7())] if k == 0 else ())
        c.text((x[k] + 0.02, y1 + 0.02), str(k + 1), pos="above right", color="accent", gap=1)
        if "\\" in words[k]:
            lines(c, (mid[k], y0 - 0.03), words[k], pos="below", gap=1)
        else:
            c.text((mid[k], y0 - 0.03), words[k], pos="below", color=ENZYME, gap=1)
    seven(c, mid[0], y)
    dot(c, (mid[0] + 0.14, 1.88))
    c.arrow((mid[0] + 0.02, 1.62), (mid[0] + 0.1, 1.8), color=SIGNAL)
    m = mid[1]
    partner(c, (m - 0.33, 1.02))
    alpha(c, (m - 0.02, 1.02))
    c.arrow((m - 0.15, 1.02), (m - 0.23, 1.02), color=GPROTEIN)
    nucleotide(c, (m + 0.27, 1.02), "GTP", on=True)
    scissors(c, (m + 0.36, 0.76), 0.08, 130)
    whole(c, (m - 0.05, 0.6), 0.9)
    nucleotide(c, (m + 0.25, 0.6), "GDP")
    m = mid[2]
    ring(c, (m, 1.0), 0.13, 2.0)
    scissors(c, (m - 0.27, 1.02), 0.1, 0)
    c.arrow((m, 0.82), (m, 0.7), color="muted")
    c.segment((m - 0.24, 0.6), (m + 0.24, 0.6), color=MESSENGER, width=2.0)
    m = mid[3]
    target(c, (m - 0.1, 0.72), 0.2, 0.15)
    tag(c, (m + 0.02, 0.92), 0.07)
    scissors(c, (m - 0.25, 1.05), 0.09, -40)
    tag(c, (m + 0.34, 1.14), 0.07)
    c.arrow((m + 0.09, 0.97), (m + 0.27, 1.09), color=ENERGY)
