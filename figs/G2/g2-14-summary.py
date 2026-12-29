"""G2, Chapter 14, fig:g2-14-summary (summary.md). The chapter on one page."""

import numpy as np

from _g2_14 import ELEM, FAINT, HOST, bar, head, inch, kernel, rna, say, scatter, w
from bhb.figlib import figure, tint

W, H = w(1), 3.58
PW, PH = 2.58, 1.74
XL, XR = 0.0, W - 2.58
YT, YB = H - 1.74, 0.0


@figure("g2-14-summary", size=(W, H), aspect="equal",
        alt="Four panels. Spots: a pale kernel with purple spots; Ds leaves a gene when Ac is there. Cut and paste: an element goes from one place to another and leaves the first empty; the target is "
            "repeated on both sides. Copy and paste: an element stays, its orange RNA is copied into DNA, and a second element stands elsewhere. In us: a square of 100 cells, 46 of them filled, with 4 of "
            "the 46 marked as cut and paste; one new insertion in about 17 births.")
def summary(c):
    inch(c, W, H)
    for x, y, name in ((XL, YT, "a spot is one family of cells"), (XR, YT, "cut and paste"), (XL, YB, "copy and paste"), (XR, YB, "in our genome")):
        c.rounded_rect(x, y, x + PW, y + PH, 0.07, fill=FAINT, color=None)
        head(c, x + PW / 2, y + PH - 0.15, name)
    # spots
    kernel(c, 0.56, YT + 0.80, 0.92, spots=scatter(21, 13, 0.045))
    x, y = 1.76, YT + 0.72
    bar(c, x - 0.56, x + 0.56, y, 0.18)
    bar(c, x - 0.02, x + 0.36, y + 0.42, 0.24, fill=ELEM)
    c.text((x + 0.17, y + 0.42), r"\strut\textbf{Ds}", pos="center", color="white")
    c.arrow((x - 0.16, y + 0.13), (x - 0.04, y + 0.32), color="ink", width=1.2)
    say(c, x, YT + 0.42, "with Ac, Ds leaves:")
    say(c, x, YT + 0.21, "the gene works")
    # cut and paste
    x = XR
    y = YT + 1.18
    for a, b in ((0.16, 0.98), (1.60, 2.42)):
        bar(c, x + a, x + b, y, 0.16)
    c.path([(x + 0.40, y - 0.08), (x + 0.74, y - 0.08), (x + 0.74, y + 0.08), (x + 0.40, y + 0.08)], closed=True, fill="white", color="dna", width=1.0, dash="densely dashed")
    c.arrow((x + 1.06, y), (x + 1.52, y), color="ink", width=1.4)
    bar(c, x + 1.84, x + 2.18, y, 0.16, fill=ELEM)
    for a in (1.75, 2.18):
        bar(c, x + a, x + a + 0.09, y, 0.16, fill="accent", color="accent")
        c.path([(x + a + 0.045, y - 0.11), (x + 2.01, y - 0.34)], color="ink", width=0.5)
    say(c, x + 0.57, y - 0.25, "empty")
    say(c, x + 1.94, y - 0.45, "the target, twice")
    say(c, x + PW / 2, YT + 0.42, "transposase cuts both ends")
    say(c, x + PW / 2, YT + 0.21, "and joins them elsewhere")
    # copy and paste
    y = YB + 0.80
    bar(c, 0.16, 2.42, y, 0.16)
    bar(c, 0.40, 0.80, y, 0.16, fill=ELEM)
    bar(c, 1.78, 2.18, y, 0.16, fill=ELEM)
    rna(c, np.array([(0.60, y + 0.13), (0.72, y + 0.34), (0.98, y + 0.42), (1.29, y + 0.36), (1.60, y + 0.42), (1.80, y + 0.36)]), 2.4)
    c.arrow((1.80, y + 0.36), (1.98, y + 0.11), color="rna", width=1.8)
    say(c, 1.29, y + 0.60, "RNA", color="rna")
    say(c, 0.60, y - 0.23, "it stays")
    say(c, 1.98, y - 0.23, "a new one")
    say(c, 1.29, YB + 0.21, "reverse transcriptase: RNA to DNA")
    # in us
    s = 0.112
    u0, v0 = XR + 0.14, YB + 0.22
    for k in range(100):
        i, j = k // 10, k % 10
        u, v = u0 + i * s, v0 + j * s
        fill = "accent" if 42 <= k < 46 else ELEM if k < 42 else tint("dna", 0.80)
        c.path([(u, v), (u + s * 0.86, v), (u + s * 0.86, v + s * 0.86), (u, v + s * 0.86)], closed=True, fill=fill, color=None)
    x = XR + 1.36
    for k, (t, color) in enumerate((("42 of 100 through", "dna"), ("RNA, 4 by cut", "ink"), ("and paste; perhaps", "ink"), ("more, up to 2/3", "ink"))):
        say(c, x, YB + 1.32 - 0.19 * k, t, "right")
    say(c, x, YB + 0.44, "new: 1 in about", "right")
    say(c, x, YB + 0.25, "17 births", "right")
