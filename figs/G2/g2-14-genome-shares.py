"""G2, Chapter 14, fig:g2-14-genome-shares (section 5). The share of mobile DNA: three counts of the human genome, and four other species.

Human: Lander 2001 (45), Hoyt 2022 (46.0; LINE 20.7, SINE 12.8, LTR 8.8, DNA 3.6), de Koning 2011 (66 to 69). Yeast: Kim 1998 (3). Arabidopsis and fruit fly: Bonnivard 2009 (14 and 20). Maize: Schnable 2009
(85)."""

import numpy as np

from _g2_14 import head, inch, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.40
X0, WIDE = 1.12, 3.72
BAR = 0.20
PARTS = [("LINE", 20.7, "series1"), ("SINE", 12.8, "series2"), ("LTR", 8.8, "series3"), ("DNA", 3.6, "series4")]


def at(v):
    return X0 + WIDE * v / 100


def box(c, a, b, y, fill, color=None, high=BAR):
    c.path([(at(a), y - high / 2), (at(b), y - high / 2), (at(b), y + high / 2), (at(a), y + high / 2)], closed=True, fill=fill, color=color, width=0.7)


@figure("g2-14-genome-shares", size=(W, H), aspect="equal",
        alt="Two groups of bars on a scale from 0 to 100 percent of the genome. Upper group, one human genome by three counts: 45 in 2001; 46 in 2022, divided into LINE 20.7, SINE 12.8, LTR 8.8 and DNA "
            "elements 3.6; and 66 to 69 in 2011 with a method that also finds short old pieces, whose last part is hatched as less certain. Lower group, other species: yeast 3, Arabidopsis 14, fruit fly "
            "20, maize 85.")
def shares(c):
    inch(c, W, H)
    y0 = 0.50
    for v in range(0, 101, 20):
        gaps = {20: [(1.10, 1.32)], 80: [(1.74, 2.15)]}.get(v, [])
        cuts = [y0] + [u for g in gaps for u in g] + [H - 0.28]
        for a, b in zip(cuts[::2], cuts[1::2]):
            c.path([(at(v), a), (at(v), b)], color="light", width=0.5)
        c.label((at(v), y0 - 0.02), str(v), pos="below", size="footnotesize", tick=True)
    c.path([(at(0), y0), (at(100), y0)], color="ink", width=0.7)
    say(c, at(50), 0.12, "percent of the genome")
    grey = tint("muted", 0.35)
    head(c, 0.0, H - 0.12, "human, three counts", "right")
    rows = [(2.96, "2001"), (2.62, "2022"), (2.04, "2011")]
    for y, name in rows:
        say(c, X0 - 0.06, y, name, "left")
    box(c, 0, 45, rows[0][0], grey)
    say(c, at(45) + 0.05, rows[0][0], "45", "right")
    a = 0.0
    y = rows[1][0]
    for name, v, color in PARTS:
        box(c, a, a + v, y, tint(color, 0.15))
        c.path([(at(a + v), y - BAR / 2), (at(a + v), y + BAR / 2)], color="white", width=1.0)
        m = at(a + v / 2) + (0.10 if name == "DNA" else 0)
        say(c, m, y - 0.22, name, color=color)
        a += v
    say(c, at(a) + 0.05, y, "46", "right")
    y = rows[2][0]
    box(c, 0, 66, y, grey)
    n = 5
    for k in range(-2, n):
        u, v = 66 + 3 * k / n, 66 + 3 * (k + 2) / n
        p, q = np.array([at(u), y - BAR / 2]), np.array([at(v), y + BAR / 2])
        lo, hi = max(0.0, (66 - u) / (v - u)), min(1.0, (69 - u) / (v - u))
        if hi > lo:
            c.path([p + (q - p) * lo, p + (q - p) * hi], color="muted", width=0.8)
    box(c, 66, 69, y, None, color="muted")
    say(c, at(69) + 0.05, y, "66 to 69, with", "right")
    say(c, at(69) + 0.05, y - 0.19, "old short pieces", "right")
    head(c, 0.0, 1.68, "other species", "right")
    for y, name, v in ((1.46, "yeast", 3), (1.21, r"\textit{Arabidopsis}", 14), (0.96, "fruit fly", 20), (0.71, "maize", 85)):
        say(c, X0 - 0.06, y, name, "left")
        box(c, 0, v, y, tint("muted", 0.60))
        say(c, at(v) + 0.05, y, str(v), "right")
