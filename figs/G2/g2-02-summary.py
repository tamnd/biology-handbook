"""G2, Chapter 2, fig:g2-02-summary. The chapter on four cards."""

import numpy as np

from _g2_02 import PAIR, STRAND, fill, head, helix_items, inch, lead, paint, rung, say, w
from bhb.figlib import figure

W, H = w(1), 3.58
BW, BH = 2.58, 1.74


def strip(c, x, y, seq, step=0.19, high=0.24):
    for i, b in enumerate(seq):
        a = x + step * i
        c.path([(a, y - high / 2), (a + step - 0.02, y - high / 2), (a + step - 0.02, y + high / 2), (a, y + high / 2)], closed=True, fill=fill(b), color=fill(b), width=0.3)
        c.text((a + step / 2 - 0.01, y), r"\strut " + b, pos="center")


@figure("g2-02-summary", size=(W, H), aspect="equal",
        alt=("Four cards. Card 1: an A-T and a G-C block of one width, with two and three hydrogen bonds. Card 2: a short double helix with "
        "its major and its minor groove, and the numbers of the fibre, 0.34 nanometres to a pair, 10 pairs to a turn, 2.0 nanometres "
        "wide. Card 3: a steep curve of absorbance against temperature, with the melting temperature at half height; more G and C, "
        "higher; more salt, higher. Card 4: two strands of letters in opposite directions; 4 to the power n sequences, at most 2n bits."))
def summary(c):
    inch(c, W, H)
    at = [(0.02, 1.82), (2.69, 1.82), (0.02, 0.02), (2.69, 0.02)]
    for (x, y), words in zip(at, ("1  Pairs of one width", "2  Two strands, two grooves", "3  Heat parts the strands", "4  Room for messages"), strict=True):
        c.rounded_rect(x, y, x + BW, y + BH, 0.08, fill="white", color="muted", width=0.9)
        head(c, x + 0.12, y + BH - 0.18, words, "right")
    # 1 pairs
    x, y = at[0]
    for top, h, words in (("A", 1.24, "two hydrogen bonds"), ("G", 0.56, "three hydrogen bonds")):
        rung(c, x + 0.62, y + h, top, 1.34, 0.24)
        c.path([(x + 0.59, y + h - 0.17), (x + 0.59, y + h + 0.17)], color=STRAND[0], width=3.2)
        c.path([(x + 1.99, y + h - 0.17), (x + 1.99, y + h + 0.17)], color=STRAND[1], width=3.2)
        say(c, x + BW / 2, y + h - 0.31, words)
    # 2 the helix
    x, y = at[1]
    items, _ = helix_items(165, 0.312, (x + 0.50, y + 0.745), 3.4, 1.1)
    paint(c, items)
    for dy, words, tip in ((1.28, "major groove", (x + 0.58, y + 0.995)), (1.02, "minor groove", (x + 0.53, y + 0.585))):
        say(c, x + 1.27, y + dy, words, "right")
        lead(c, (x + 1.25, y + dy), tip)
        c.circle(tip, 0.02, fill="ink", color="ink", width=0.3)
    for dy, words in ((0.66, r"$0.34$ nm to a pair"), (0.44, r"$10$ pairs to a turn"), (0.22, r"$2.0$ nm wide")):
        say(c, x + 1.27, y + dy, words, "right")
    # 3 the curve
    x, y = at[2]
    x0, y0, wide, high = x + 0.36, y + 0.76, 1.95, 0.60
    c.arrow((x0, y0), (x0 + wide + 0.08, y0), width=0.8)
    c.arrow((x0, y0), (x0, y0 + high + 0.08), width=0.8)
    u = np.linspace(0, 1, 90)
    v = 0.12 + 0.70 / (1 + np.exp(-20 * (u - 0.55)))
    c.path(np.column_stack([x0 + wide * u, y0 + high * v]), color="ink", width=2.2)
    mid = (x0 + wide * 0.55, y0 + high * 0.47)
    c.path([(mid[0], y0), mid], color="ink", width=0.8, dash="dashed")
    c.circle(mid, 0.035, fill="ink", color="ink", width=0.3)
    say(c, mid[0], y0 - 0.13, r"$T_\text{m}$")
    say(c, x0 + 0.05, y0 + high - 0.02, "absorbance", "right")
    say(c, x0 + wide + 0.10, y0 - 0.13, "temperature", "left")
    say(c, x + 0.14, y + 0.38, r"more G and C: higher $T_\text{m}$", "right")
    say(c, x + 0.14, y + 0.17, r"more salt: higher $T_\text{m}$", "right")
    # 4 messages
    x, y = at[3]
    seq = "GATTACAG"
    a = x + 0.53
    strip(c, a, y + 1.18, seq)
    strip(c, a, y + 0.92, "".join(PAIR[b] for b in seq))
    e = a + 8 * 0.19 - 0.02
    for dy, shade, l, r in ((1.35, STRAND[0], "5'", "3'"), (0.75, STRAND[1], "3'", "5'")):
        c.path([(a - 0.02, y + dy), (e + 0.02, y + dy)], color=shade, width=3.2)
        say(c, a - 0.08, y + dy, l, "left")
        say(c, e + 0.08, y + dy, r, "right")
    say(c, x + BW / 2, y + 0.44, r"$n$ pairs: $4^{n}$ sequences")
    say(c, x + BW / 2, y + 0.20, r"at most $2n$ bits")
